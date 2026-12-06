import streamlit as st


def apply_custom_design():
    st.markdown("""
    <style>
    /* Основа */
    .stApp {
        background: #263D27;
    }

    /* Скрытие */
    #MainMenu, footer, header {
        visibility: hidden;
    }

    /* Центр */
    .block-container {
        min-height: 100vh;
        display: flex;
        flex-direction: column;
        justify-content: center;
        padding-top: 0 !important;
        padding-bottom: 0 !important;
        max-width: 900px;
    }

    /* Приветствие */
    .welcome-box {
        background: #C2EFB5;
        padding: 45px 35px;
        border-radius: 18px;
        text-align: center;
        margin: 0 0 25px;
    }

    .welcome-title {
        font-size: 38px;
        font-weight: 800;
        color: #263D27;
        line-height: 1.2;
        margin-bottom: 18px;
    }

    .welcome-subtitle {
        font-size: 16px;
        color: #354D35;
        max-width: 520px;
        margin: 0 auto;
        line-height: 1.6;
    }

    /* Инфо */
    .features-grid {
        display: flex;
        justify-content: center;
        gap: 12px;
        flex-wrap: wrap;
        margin-top: 25px;
    }

    .feature-item {
        background: #9DD05E;
        color: #263D27;
        padding: 10px 16px;
        border-radius: 10px;
        font-size: 14px;
        font-weight: 600;
    }

    /* Кнопки */
    .stButton {
        display: flex;
        justify-content: center;
        width: 100%;
    }

    .stButton > button {
        width: 100%;
        max-width: 700px;
        min-height: 65px;
        background: #9DD05E;
        color: #263D27;
        border: none;
        border-radius: 10px;
        font-size: 20px;
        font-weight: 600;
        transition: 0.2s;
    }

    .stButton > button:hover {
        background: #C2EFB5;
        color: #263D27;
        border: none;
    }

    /* Заголовки */
    h1, h2, h3 {
        color: #C2EFB5 !important;
    }

    /* Подписи */
    [data-testid="stCaptionContainer"] {
        color: #C2EFB5 !important;
    }

    /* Уведомления */
    [data-testid="stAlert"] {
        background: #C2EFB5;
        color: #263D27;
        border: none;
        border-radius: 10px;
    }
    </style>
    """, unsafe_allow_html=True)


def render_welcome_screen():
    st.html("""
    <div class="welcome-box">
        <div class="welcome-title">
            Ваш персональный<br>AI-Диетолог
        </div>

        <div class="welcome-subtitle">
            Получите готовый рацион питания на 7 дней
            с учетом ваших параметров, цели по весу
            и исключенных продуктов
        </div>

        <div class="features-grid">
            <div class="feature-item">Меню на 7 дней</div>
            <div class="feature-item">Список покупок в конце</div>
            <div class="feature-item">Учет аллергий</div>
        </div>
    </div>
    """)
