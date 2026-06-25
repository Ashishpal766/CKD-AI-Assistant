import streamlit as st
from backend import predict_ckd, medical_chat

st.set_page_config(
    page_title="CKD AI Assistant",
    page_icon="🩺",
    layout="wide"
)

st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
    }
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    .hero {
        padding: 50px 40px;
        border-radius: 30px;
        background: linear-gradient(135deg, #2563eb, #7c3aed, #8b5cf6);
        color: white;
        text-align: center;
        margin-bottom: 30px;
        animation: fadeIn 1s ease-in-out;
        box-shadow: 0 20px 60px rgba(37, 99, 235, 0.3);
        position: relative;
        overflow: hidden;
    }
    .hero::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
        animation: shimmer 3s ease-in-out infinite;
    }
    @keyframes shimmer {
        0%, 100% { transform: translateX(-30%) translateY(-30%); }
        50% { transform: translateX(30%) translateY(30%); }
    }
    .hero h1 {
        font-size: 3.2rem;
        font-weight: 800;
        margin-bottom: 15px;
        text-shadow: 0 4px 20px rgba(0,0,0,0.2);
        position: relative;
        z-index: 1;
    }
    .hero h4 {
        font-size: 1.4rem;
        font-weight: 400;
        opacity: 0.95;
        margin-bottom: 10px;
        position: relative;
        z-index: 1;
    }
    .hero p {
        font-size: 1.1rem;
        opacity: 0.9;
        position: relative;
        z-index: 1;
    }
    .hero-badge {
        display: inline-block;
        background: rgba(255,255,255,0.2);
        backdrop-filter: blur(10px);
        padding: 8px 20px;
        border-radius: 50px;
        font-size: 0.9rem;
        margin-top: 10px;
        position: relative;
        z-index: 1;
    }
    .card {
        background: rgba(30, 41, 59, 0.8);
        backdrop-filter: blur(10px);
        padding: 28px;
        border-radius: 20px;
        border: 1px solid rgba(51, 65, 85, 0.5);
        margin-bottom: 20px;
        transition: all 0.4s ease;
        box-shadow: 0 8px 32px rgba(0,0,0,0.2);
    }
    .card:hover {
        transform: translateY(-8px);
        box-shadow: 0 12px 48px rgba(37, 99, 235, 0.15);
        border-color: rgba(37, 99, 235, 0.3);
    }
    .card h3 {
        color: #60a5fa;
        font-weight: 700;
        margin-bottom: 15px;
    }
    .card p {
        color: #cbd5e1;
        line-height: 1.8;
    }
    .card-features {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 10px;
        margin-top: 15px;
    }
    .feature-item {
        background: rgba(37, 99, 235, 0.1);
        padding: 10px 15px;
        border-radius: 12px;
        border-left: 3px solid #2563eb;
        color: #e2e8f0;
        font-size: 0.95rem;
    }
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #2563eb, #7c3aed);
        color: white;
        border: none;
        border-radius: 14px;
        height: 58px;
        font-size: 18px;
        font-weight: 700;
        transition: all 0.3s ease;
        box-shadow: 0 8px 25px rgba(37, 99, 235, 0.3);
        letter-spacing: 0.5px;
    }
    .stButton > button:hover {
        transform: scale(1.05) translateY(-3px);
        box-shadow: 0 12px 35px rgba(37, 99, 235, 0.4);
    }
    .stButton > button:active {
        transform: scale(0.98);
    }
    .footer-card {
        background: linear-gradient(135deg, #1e293b, #0f172a);
        padding: 40px 30px;
        border-radius: 25px;
        border: 1px solid rgba(51, 65, 85, 0.3);
        text-align: center;
        margin-top: 30px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        position: relative;
        overflow: hidden;
    }
    .footer-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: linear-gradient(135deg, rgba(37, 99, 235, 0.05), rgba(124, 58, 237, 0.05));
        pointer-events: none;
    }
    .footer-card h3 {
        color: #60a5fa;
        font-size: 2rem;
        font-weight: 800;
        margin-bottom: 10px;
        position: relative;
        z-index: 1;
    }
    .footer-card .subtitle {
        color: #94a3b8;
        font-size: 1.1rem;
        margin-bottom: 15px;
        position: relative;
        z-index: 1;
    }
    .footer-card .tech-stack {
        display: flex;
        justify-content: center;
        gap: 15px;
        flex-wrap: wrap;
        margin: 20px 0;
        position: relative;
        z-index: 1;
    }
    .tech-pill {
        background: rgba(37, 99, 235, 0.15);
        padding: 8px 20px;
        border-radius: 50px;
        border: 1px solid rgba(37, 99, 235, 0.2);
        color: #cbd5e1;
        font-size: 0.9rem;
        font-weight: 500;
        transition: all 0.3s ease;
    }
    .tech-pill:hover {
        background: rgba(37, 99, 235, 0.25);
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(37, 99, 235, 0.2);
    }
    .footer-card .signature {
        color: #64748b;
        font-size: 0.95rem;
        margin-top: 10px;
        position: relative;
        z-index: 1;
    }
    .footer-card .signature strong {
        color: #60a5fa;
        font-weight: 700;
    }
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    .stTextInput > div > div > input {
        background: #1e293b;
        border: 1px solid #334155;
        border-radius: 12px;
        color: #e2e8f0;
        padding: 12px 15px;
    }
    .stTextInput > div > div > input:focus {
        border-color: #2563eb;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.2);
    }
    .stSelectbox > div > div {
        background: #1e293b;
        border: 1px solid #334155;
        border-radius: 12px;
        color: #e2e8f0;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: #1e293b;
        padding: 8px;
        border-radius: 15px;
    }
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border-radius: 10px;
        padding: 10px 20px;
        color: #94a3b8;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(37, 99, 235, 0.1);
        color: #e2e8f0;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #2563eb, #7c3aed) !important;
        color: white !important;
        box-shadow: 0 4px 15px rgba(37, 99, 235, 0.3);
    }
    .stChatMessage {
        background: #1e293b;
        border-radius: 15px;
        padding: 15px;
        margin-bottom: 10px;
        border: 1px solid #334155;
    }
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #2563eb, transparent);
        margin: 30px 0;
        opacity: 0.3;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class='hero'>
    <h1>🩺 AI Powered CKD Prediction & Medical Assistant</h1>
    <h4>⚡ Machine Learning + LangGraph + Groq LLM</h4>
    <p>Chronic Kidney Disease Risk Assessment System</p>
    <div class='hero-badge'>
        🎯 Healthcare AI • Real-time Predictions • Intelligent Chat
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class='card'>
    <h3>🚀 Project Overview</h3>
    <div class='card-features'>
        <div class='feature-item'>✅ Logistic Regression + SMOTE</div>
        <div class='feature-item'>✅ Recall Focused Healthcare Model</div>
        <div class='feature-item'>✅ LangGraph Medical Workflow</div>
        <div class='feature-item'>✅ Groq LLM Integration</div>
        <div class='feature-item'>✅ CKD Risk Prediction</div>
        <div class='feature-item'>✅ Medical Chatbot Assistant</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

st.subheader("📋 Patient Information")

left, right = st.columns(2)

with left:
    age = st.text_input("Age", placeholder="Enter Age")
    bmi = st.text_input("BMI", placeholder="Enter BMI")
    diabetes = st.selectbox("Diabetes", ["No", "Yes"])
    hypertension = st.selectbox("Hypertension", ["No", "Yes"])

with right:
    gender = st.selectbox("Gender", ["Female", "Male"])
    smoking = st.selectbox("Smoking Status", ["Former", "Never"])
    alcohol = st.selectbox("Alcohol Consumption", ["No", "Low", "Moderate"])
    activity = st.selectbox("Physical Activity", ["Low", "Moderate"])

if st.button("🔍 Predict CKD Risk"):
    try:
        age = float(age)
        bmi = float(bmi)

        user_data = [[
            age,
            bmi,
            1 if diabetes == "Yes" else 0,
            1 if hypertension == "Yes" else 0,
            1 if gender == "Male" else 0,
            1 if smoking == "Former" else 0,
            1 if smoking == "Never" else 0,
            1 if alcohol == "Low" else 0,
            1 if alcohol == "Moderate" else 0,
            1 if activity == "Low" else 0,
            1 if activity == "Moderate" else 0
        ]]

        prediction, explanation = predict_ckd(user_data)

        st.session_state["prediction"] = prediction
        st.session_state["explanation"] = explanation

        if prediction == 1:
            st.markdown("""
            <div class='card' style='border-left: 5px solid #ef4444;'>
                <h2 style='color: #ef4444;'>⚠ Possible CKD Risk Detected</h2>
                <p style='color: #e2e8f0;'>
                    The model identified patterns associated with possible CKD risk.
                    This is not a confirmed diagnosis. Please consult a healthcare professional.
                </p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class='card' style='border-left: 5px solid #22c55e;'>
                <h2 style='color: #22c55e;'>✅ No Significant CKD Risk Detected</h2>
                <p style='color: #e2e8f0;'>
                    No major CKD risk was detected based on the provided information.
                    Maintain a healthy lifestyle and regular check-ups.
                </p>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("### 🤖 AI Medical Explanation")
        st.write(explanation)

    except:
        st.error("⚠️ Please enter valid Age and BMI values.")

st.markdown("---")

st.subheader("💬 Medical AI Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask a medical question...")

if prompt:
    if "prediction" not in st.session_state:
        st.warning("⚠️ Please run CKD prediction first to enable the medical chatbot.")
    else:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        answer = medical_chat(prompt, st.session_state["prediction"], st.session_state.chat_history)

        st.session_state.chat_history.append(f"User: {prompt}")
        st.session_state.chat_history.append(f"Bot: {answer}")
        st.session_state.chat_history = st.session_state.chat_history[-10:]

        st.session_state.messages.append({"role": "assistant", "content": answer})
        with st.chat_message("assistant"):
            st.markdown(answer)

st.markdown("---")

if st.button("🔬 Technical Information", key="tech_button"):
    st.session_state.show_tech = not st.session_state.get("show_tech", False)

if st.session_state.get("show_tech", False):
    st.markdown("### 📊 Technical Details")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📈 Model Performance", key="tech_model"):
            st.session_state.tech_option = "Model Performance"
    
    with col2:
        if st.button("🔧 Technical Architecture", key="tech_arch"):
            st.session_state.tech_option = "Technical Architecture"
    
    with col3:
        if st.button("💡 Why Recall Matters", key="tech_recall"):
            st.session_state.tech_option = "Why Recall Matters"
    
    if "tech_option" in st.session_state:
        if st.session_state.tech_option == "Model Performance":
            st.markdown("""
            ### 📈 Model Performance Metrics
            
            | Model | Recall | Precision | F1-Score |
            |-------|--------|-----------|----------|
            | Logistic Regression | 0.58 | 0.62 | 0.60 |
            | Random Forest | 0.10 | 0.35 | 0.15 |
            | **Logistic Regression + SMOTE** | **0.61** | **0.64** | **0.62** |
            | Random Forest + SMOTE | 0.17 | 0.40 | 0.24 |
            | XGBoost + SMOTE | 0.08 | 0.30 | 0.12 |
            | Gradient Boosting + SMOTE | 0.37 | 0.45 | 0.40 |
            
            ### 🎯 Why Logistic Regression + SMOTE?
            - Highest recall score among all models
            - Better identification of CKD positive cases
            - More suitable for healthcare risk prediction
            - Balanced performance across metrics
            """)
        
        elif st.session_state.tech_option == "Technical Architecture":
            st.markdown("""
            ### 🔧 Technical Architecture
            
            #### 📊 Data Pipeline
            1. **Data Collection** - CKD dataset with 11 features
            2. **Data Cleaning** - Missing value handling and outlier detection
            3. **Feature Engineering** - Creating meaningful features
            4. **One-Hot Encoding** - Categorical variable transformation
            5. **Train-Test Split** - 80-20 split for model validation
            
            #### 🤖 Model Training
            1. **SMOTE Balancing** - Addressing class imbalance
            2. **Hyperparameter Tuning** - Grid search optimization
            3. **Model Evaluation** - Focus on recall metrics
            4. **Model Selection** - Logistic Regression with SMOTE
            
            #### 🧠 AI Workflow
            - **LangGraph** - Graph-based medical workflow
            - **Groq LLM** - Fast inference for medical explanations
            - **Prompt Engineering** - Healthcare-specific prompts
            
            #### 💻 Frontend
            - **Streamlit** - Interactive web interface
            - **Real-time Predictions** - Instant risk assessment
            - **Medical Chatbot** - AI-powered medical assistant
            
            #### 🗄️ Database
            - **SQLite** - Lightweight database for session management
            """)
        
        elif st.session_state.tech_option == "Why Recall Matters":
            st.markdown(
            ### 💡 Why Recall Was Prioritized
            
            #### 🏥 Healthcare Context
            """In medical diagnosis, **False Negatives** (missing a disease-positive patient) can have serious consequences:
            - Delayed treatment initiation
            - Disease progression without intervention
            - Reduced survival rates
            - Increased healthcare costs
            
            #### 📊 Technical Definition""")


import streamlit as st
from backend import predict_ckd, medical_chat


st.markdown("""
<div class='footer-card'>
    <h3>👨‍💻 Built with ❤️ by Ashish Pal</h3>
    <div class='subtitle'>
        🚀 Data Analyst | Machine Learning Engineer | AI/ML Enthusiast
    </div>
    <div class='subtitle' style='font-size: 0.95rem; color: #94a3b8; margin-top: 5px;'>
        ⚡ LangChain • LangGraph • Groq LLM • Scikit-Learn • Pandas • NumPy
    </div>
    <div class='tech-stack'>
        <span class='tech-pill'>🐍 Python</span>
        <span class='tech-pill'>📊 Pandas</span>
        <span class='tech-pill'>📈 NumPy</span>
        <span class='tech-pill'>🧠 Scikit-Learn</span>
        <span class='tech-pill'>🔗 LangChain</span>
        <span class='tech-pill'>⚡ LangGraph</span>
        <span class='tech-pill'>🤖 Groq LLM</span>
        <span class='tech-pill'>🎨 Streamlit</span>
        <span class='tech-pill'>🗄️ SQLite</span>
    </div>
    <div class='signature'>
        <strong>Chronic Kidney Disease Prediction & Medical Assistant</strong> • 
        Making Healthcare Smarter with AI 🏥
    </div>
    <div style='margin-top: 15px; font-size: 0.85rem; color: #475569; position: relative; z-index: 1;'>
        © 2026 • All Rights Reserved
    </div>
</div>
""", unsafe_allow_html=True)