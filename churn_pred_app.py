
import streamlit as st
import pickle
import pandas as pd

# UI Improvement 1: Browser tab title and icon
st.set_page_config(
    page_title="Customer Churn Predictor",
    page_icon="📊",
    layout="centered"
)

# Load the saved machine learning model
with open("churn_predictor.pkl", "rb") as file:
    model = pickle.load(file)

# Original model features - do not change
FEATURES = [
    "SeniorCitizen", "Partner", "tenure", "Contract",
    "InternetService", "PaperlessBilling", "MonthlyCharges"
]

# Original prediction function
def predict_churn(model, features):
    customer = pd.DataFrame([features], columns=FEATURES)
    prediction = model.predict(customer)[0]
    probability = model.predict_proba(customer)[0][1]
    return prediction, probability


def main():

    # Required: Full name in header
    st.title("Customer Churn Predictor")
    st.subheader("Built by Stefan Baković")

    st.write(
        "Identify at-risk customers and support "
        "proactive customer retention strategies."
    )

    st.divider()

    # UI Improvement 2: Two-column layout
    col1, col2 = st.columns(2)

    # UI Improvement 3: Input help tooltips
    with col1:
        st.markdown("### Customer Profile")

        senior = st.radio(
            "Senior citizen (65 or older)?",
            ("No", "Yes"),
            help="Whether the customer is 65 or older."
        )

        partner = st.radio(
            "Has a partner?",
            ("No", "Yes"),
            help="Whether the customer has a partner."
        )

        tenure = st.number_input(
            "Tenure (months with the company)",
            min_value=0,
            max_value=72,
            step=1,
            value=12,
            help="Number of months the customer has been with the company."
        )

        contract = st.selectbox(
            "Contract type",
            ["Month-to-month", "One year", "Two year"],
            help="The customer's current service contract."
        )

    with col2:
        st.markdown("### Service and Billing")

        internet = st.selectbox(
            "Internet service",
            ["No", "DSL", "Fiber optic"],
            help="The type of internet service the customer uses."
        )

        paperless = st.radio(
            "Paperless billing?",
            ("No", "Yes"),
            help="Whether the customer receives electronic bills."
        )

        monthly = st.number_input(
            "Monthly charges (USD)",
            min_value=0.0,
            max_value=200.0,
            step=0.01,
            value=70.0,
            help="The customer's current monthly service charges."
        )

    # Original numerical encodings - do not change
    yes_no = {"No": 0, "Yes": 1}

    contract_code = {
        "Month-to-month": 0,
        "One year": 1,
        "Two year": 2
    }

    internet_code = {
        "No": 0,
        "DSL": 1,
        "Fiber optic": 2
    }

    # Original feature order - do not change
    features = [
        yes_no[senior],
        yes_no[partner],
        tenure,
        contract_code[contract],
        internet_code[internet],
        yes_no[paperless],
        monthly
    ]

    # Generate prediction
    if st.button(
        "Predict Customer Churn",
        type="primary",
        use_container_width=True
    ):

        prediction, probability = predict_churn(
            model, features
        )

        st.divider()
        st.header("Prediction Results")

        # UI Improvement 4: Color-coded results
        if prediction == 1:
            st.error("Prediction: Likely to CHURN")
        else:
            st.success("Prediction: Likely to STAY")

        # UI Improvement 5: Visual probability
        st.metric(
            "Estimated Churn Probability",
            f"{probability:.0%}"
        )

        st.progress(float(probability))

        # UI Improvement 6: Retention recommendations
        st.subheader("Recommended Retention Action")

        if prediction == 1:
            if contract == "Month-to-month":
                st.write(
                    "Consider offering a one-year contract "
                    "or a loyalty discount to encourage retention."
                )
            else:
                st.write(
                    "Contact the customer to review their "
                    "service satisfaction and pricing."
                )
        else:
            st.write(
                "Maintain service quality and reinforce "
                "customer loyalty through periodic check-ins."
            )

    # UI Improvement 7: Course footer
    st.divider()
    st.caption(
        "BSAN 6500 | Digital Transformation with "
        "Emerging Technologies | Fall 2026"
    )


if __name__ == "__main__":
    main()
