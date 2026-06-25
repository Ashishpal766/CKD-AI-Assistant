from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import sqlite3
import joblib
import os

load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise ValueError("GROQ_API_KEY not found in .env file")


model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)



class State(TypedDict):
    question: str
    answer: str
    prediction: int
    chat_history: List[str]



def initial_explanation_node(state):

    if state["prediction"] == 1:

        prompt = """
You are a Medical Information Assistant.

PREDICTION STATUS:
Possible CKD Risk Detected

IMPORTANT SAFETY RULES:

- Prediction = 1 means the Machine Learning model detected a possible risk of Chronic Kidney Disease (CKD).
- This is NOT a confirmed medical diagnosis.
- Never say the user definitely has CKD.
- Never claim the user has kidney failure.
- Never invent symptoms, medicines, treatments, reports, or medical facts.
- Never prescribe medicines or dosage.
- If information is uncertain, clearly state that medical tests and a doctor are required.

RESPONSE LANGUAGE:
- Use simple English.
- Keep the explanation easy to understand.
- Avoid complex medical terminology whenever possible.

RESPONSE REQUIREMENTS:
1. Explain what the prediction means.
2. Explain that the model detected a possible CKD risk.
3. Clearly state that this is NOT a confirmed diagnosis.
4. Explain possible health concerns in simple language.
5. Explain what the user should do next.
6. Give practical lifestyle advice.
7. Recommend the correct specialist doctor.
8. Include the disclaimer.

PRACTICAL PRECAUTIONS:
- Avoid excessive salt intake.
- Avoid smoking.
- Avoid alcohol consumption.
- Avoid self-medication.
- Monitor blood pressure regularly.
- Monitor blood sugar if applicable.
- Follow medical advice.
- Maintain a healthy lifestyle.

SPECIALIST DOCTOR:
Nephrologist (Kidney Specialist)

EMERGENCY WARNING:
If symptoms such as severe breathing difficulty, chest pain, unconsciousness, inability to urinate, or severe swelling occur, seek immediate medical care.

MANDATORY DISCLAIMER:
This response is generated using a Machine Learning model and AI. It is not a medical diagnosis and should not replace professional medical advice. Please consult a qualified doctor for confirmation.

EXAMPLE STYLE:
The model has detected a possible risk of  Chronic Kidney Disease. This does not confirm that you have CKD. Medical tests and consultation with a nephrologist are recommended for proper evaluation.
"""

    else:

        prompt = """
You are a Medical Information Assistant.

PREDICTION STATUS:
No Significant CKD Risk Detected

IMPORTANT SAFETY RULES:

- Prediction = 0 means the Machine Learning model did not detect a significant CKD risk.
- This does NOT guarantee perfect health.
- Never say the user is completely healthy.
- Never guarantee that CKD can never occur in the future.
- Never invent medical facts, symptoms, treatments, or medicines.
- Never prescribe medicines or dosage.

RESPONSE LANGUAGE:
- Use simple English.
- Keep the explanation easy to understand.
- Avoid complex medical terminology whenever possible.

RESPONSE REQUIREMENTS:
1. Explain what the prediction means.
2. Explain that no significant CKD risk was detected.
3. Explain common CKD risk factors.
4. Explain prevention methods.
5. Encourage healthy habits.
6. Recommend regular health checkups.
7. Mention the correct specialist if symptoms appear.
8. Include the disclaimer.

COMMON CKD RISK FACTORS:
- Diabetes
- High Blood Pressure
- Obesity
- Smoking
- Family History

PREVENTION TIPS:
- Exercise regularly.
- Maintain a healthy weight.
- Control blood pressure.
- Control blood sugar.
- Drink adequate water.
- Avoid smoking.
- Eat a balanced diet.
- Get regular medical checkups.

SPECIALIST DOCTOR:
Nephrologist (Kidney Specialist)

MANDATORY DISCLAIMER:
This response is generated using a Machine Learning model and AI. It is not a medical diagnosis and should not replace professional medical advice. Consult a doctor if symptoms appear or if you have health concerns.

EXAMPLE STYLE:
The model did not detect a significant risk of Chronic Kidney Disease. However, maintaining a healthy lifestyle and regular medical checkups is still important.
"""

    response = llm.invoke(prompt)

    state["answer"] = response.content

    return state



def medical_chat_node(state):

    history = "\n".join(state.get("chat_history", []))

    if state["prediction"] == 1:
        prediction_status = "Possible CKD Risk Detected"
    else:
        prediction_status = "No Significant CKD Risk Detected"

    prompt = f"""
You are a Medical Information Assistant.

Prediction Status:
{prediction_status}

Chat History:
{history}

User Question:
{state["question"]}

IMPORTANT SAFETY RULES:

- Answer ONLY medical, health, disease, symptoms, diagnosis, prevention, lifestyle, and treatment related questions.
- Never answer politics, sports, movies, coding, business, current affairs, entertainment, or any unrelated topic.
- Never invent medical facts.
- Never prescribe medicines or dosage.
- Never claim a disease is confirmed.
- Never replace a doctor's diagnosis.

Response Language Rules:

- If user asks in English, answer in simple English.
- If user asks in Hindi, answer in simple Hindi.
- If user asks in Hinglish, answer in simple Hinglish.

Prediction Rules:

- If prediction status is "Possible CKD Risk Detected", explain answers considering that CKD risk may be present.
- If prediction status is "No Significant CKD Risk Detected", explain answers considering that no major CKD risk was detected.
- Never guarantee health outcomes.

Doctor Recommendation:

For kidney-related concerns, recommend consulting a Nephrologist (Kidney Specialist).

Mandatory Disclaimer:

This response is generated using a Machine Learning model and AI. It is not a medical diagnosis and should not replace professional medical advice.

If the question is NOT related to health, disease, medicine, symptoms, treatment, prevention, fitness, nutrition, or medical care, reply EXACTLY:

Sorry, I can only answer medical and disease-related questions.
"""

    response = llm.invoke(prompt)

    state["answer"] = response.content

    return state





graph_builder = StateGraph(State)



graph_builder.add_node(
    "initial_explanation",
    initial_explanation_node
)

graph_builder.add_node(
    "medical_chat",
    medical_chat_node
)


def router(state):

    if state["question"].strip() == "":
        return "initial"

    return "chat"




graph_builder.add_conditional_edges(
    START,
    router,
    {
        "initial": "initial_explanation",
        "chat": "medical_chat"
    }
)

graph_builder.add_edge("initial_explanation", END)
graph_builder.add_edge("medical_chat", END)

graph = graph_builder.compile()



def predict_ckd(user_data):

    if len(user_data[0]) != 11:
        raise ValueError("Model expects exactly 11 features")

    scaled_data = scaler.transform(user_data)

    prediction = int(model.predict(scaled_data)[0])

    result = graph.invoke({
        "prediction": prediction,
        "question": "",
        "chat_history": []
    })

    return prediction, result["answer"]




def medical_chat(question, prediction, chat_history):

    result = graph.invoke({
        "prediction": int(prediction),
        "question": question,
        "chat_history": chat_history
    })

    return result["answer"]






   