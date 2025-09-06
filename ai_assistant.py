import streamlit as st
import uuid
import datetime
import database
import google.generativeai as genai
import time

def show():
    """
    Displays the AI Assistant chat interface for creating pipeline metadata.
    This version integrates with the Gemini Pro API.
    """
    st.subheader("🤖 Assistant")
    st.write("I can help you build and manage your data pipelines. How can I assist you today?")

    # --- Gemini API Configuration ---
    try:
        gemini_api_key = 0 #gemini key
        genai.configure(api_key=gemini_api_key)
        model = genai.GenerativeModel('gemini-pro')
    except Exception as e:
        st.error(f"Failed to configure Gemini API. Please check your API key in `.streamlit/secrets.toml`. Error: {e}")
        return

    # --- Initialize Session State for the AI Assistant ---
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "ai_state" not in st.session_state:
        st.session_state.ai_state = {
            "step": "start",
            "pipeline_data": {
                "id": str(uuid.uuid4().hex[:8]),
                "INSERTED_TS": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "UPDATED_TS": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "IS_ACTIVE": 'Y',
                "INSERTED_BY": "AI Assistant",
                "UPDATED_BY": "AI Assistant"
            },
            "questions": [],
            "current_question_index": 0
        }
    
    # Define questions for each layer (as in previous code)
    question_maps = {
        "L0": [
            ("What is the name of the pipeline?", "DATA_FLOW_GROUP_ID"),
            ("What is the Business Unit?", "BUSINESS_UNIT"),
            ("What is the Product Owner's email?", "PRODUCT_OWNER"),
            ("What is the Trigger Type? (e.g., DLT, JOB)", "TRIGGER_TYPE"),
            ("What is the Business Object Name?", "BUSINESS_OBJECT_NAME"),
            ("What is the ETL Layer? (Should be L0)", "ETL_LAYER"),
            ("What is the Compute Class? (e.g., Small, Medium, Large)", "COMPUTE_CLASS"),
            ("What is the Compute Class for Dev?", "COMPUTE_CLASS_DEV"),
            ("What is the Data SME?", "DATA_SME"),
            ("What is the Ingestion Mode?", "INGESTION_MODE"),
            ("What is the Ingestion Bucket?", "INGESTION_BUCKET"),
            ("What are the Spark Configs?", "SPARK_CONFIGS"),
            ("What is the Cost Center?", "COST_CENTER"),
            ("What is the Warning Threshold in minutes? (e.g., 60)", "WARNING_THRESHOLD_MINS"),
            ("What is the LOB (Line of Business)?", "LOB"),
            ("What is the Warning DL Group?", "WARNING_DL_GROUP"),
            ("What is the minimum version?", "min_version"),
            ("What is the maximum version?", "max_version"),
            ("What is the data source?", "SOURCE"),
            ("What is the source schema?", "SOURCE_OBJ_SCHEMA"),
            ("What is the source object name?", "SOURCE_OBJ_NAME"),
            ("What is the input file format?", "INPUT_FILE_FORMAT"),
            ("What is the storage type?", "STORAGE_TYPE"),
            ("What is the Delimiter?", "DELIMETER"),
            ("What is the custom schema?", "CUSTOM_SCHEMA"),
            ("What is the DQ Logic?", "DQ_LOGIC"),
            ("What is the CDC Logic?", "CDC_LOGIC"),
            ("What is the Transform Query?", "TRANSFORM_QUERY"),
            ("What is the Load Type?", "LOAD_TYPE"),
            ("What is the Prestag Flag? (Y/N)", "PRESTAG_FLAG"),
            ("What is the partition?", "PARTITION"),
            ("Is this a Lift & Shift? (LS Flag: Y/N)", "LS_FLAG"),
            ("What are the Lift & Shift details?", "LS_DETAIL"),
        ],
        "L1": [
            ("What is the name of the pipeline?", "DATA_FLOW_GROUP_ID"),
            ("What is the Business Unit?", "BUSINESS_UNIT"),
            ("What is the Product Owner's email?", "PRODUCT_OWNER"),
            ("What is the Trigger Type? (e.g., DLT, JOB)", "TRIGGER_TYPE"),
            ("What is the Business Object Name?", "BUSINESS_OBJECT_NAME"),
            ("What is the ETL Layer? (Should be L1)", "ETL_LAYER"),
            ("What is the Compute Class? (e.g., Small, Medium, Large)", "COMPUTE_CLASS"),
            ("What is the Compute Class for Dev?", "COMPUTE_CLASS_DEV"),
            ("What is the Data SME?", "DATA_SME"),
            ("What is the Ingestion Mode?", "INGESTION_MODE"),
            ("What is the Spark Configs?", "SPARK_CONFIGS"),
            ("What is the Cost Center?", "COST_CENTER"),
            ("What is the Warning Threshold in minutes? (e.g., 60)", "WARNING_THRESHOLD_MINS"),
            ("What is the LOB (Line of Business)?", "LOB"),
            ("What is the Warning DL Group?", "WARNING_DL_GROUP"),
            ("What is the minimum version?", "min_version"),
            ("What is the maximum version?", "max_version"),
            ("What is the target schema?", "TARGET_OBJ_SCHEMA"),
            ("What is the target object name?", "TARGET_OBJ_NAME"),
            ("What is the Priority? (e.g., Low, Medium, High)", "PRIORITY"),
            ("What is the target object type? (Table/MV)", "TARGET_OBJ_TYPE"),
            ("What is the Transform Query?", "TRANSFORM_QUERY"),
            ("What are the Generic Scripts?", "GENERIC_SCRIPTS"),
            ("What is the source primary key?", "SOURCE_PK"),
            ("What is the target primary key?", "TARGET_PK"),
            ("What is the Load Type? (FULL/DELTA/SCD)", "LOAD_TYPE"),
            ("What is the Partition Method?", "PARTITION_METHOD"),
            ("What is the Partition or Index?", "PARTITION_OR_INDEX"),
            ("What are the custom script parameters?", "CUSTOM_SCRIPT_PARAMS"),
            ("What are the retention details?", "RETENTION_DETAILS"),
        ],
        "L2": [
            ("What is the name of the pipeline?", "DATA_FLOW_GROUP_ID"),
            ("What is the Business Unit?", "BUSINESS_UNIT"),
            ("What is the Product Owner's email?", "PRODUCT_OWNER"),
            ("What is the Trigger Type? (e.g., DLT, JOB)", "TRIGGER_TYPE"),
            ("What is the Business Object Name?", "BUSINESS_OBJECT_NAME"),
            ("What is the ETL Layer? (Should be L2)", "ETL_LAYER"),
            ("What is the Compute Class? (e.g., Small, Medium, Large)", "COMPUTE_CLASS"),
            ("What is the Compute Class for Dev?", "COMPUTE_CLASS_DEV"),
            ("What is the Data SME?", "DATA_SME"),
            ("What is the Ingestion Mode?", "INGESTION_MODE"),
            ("What is the Spark Configs?", "SPARK_CONFIGS"),
            ("What is the Cost Center?", "COST_CENTER"),
            ("What is the Warning Threshold in minutes? (e.g., 60)", "WARNING_THRESHOLD_MINS"),
            ("What is the LOB (Line of Business)?", "LOB"),
            ("What is the Warning DL Group?", "WARNING_DL_GROUP"),
            ("What is the minimum version?", "min_version"),
            ("What is the maximum version?", "max_version"),
            ("What is the target schema?", "TARGET_OBJ_SCHEMA"),
            ("What is the target object name?", "TARGET_OBJ_NAME"),
            ("What is the Priority? (e.g., Low, Medium, High)", "PRIORITY"),
            ("What is the target object type? (Table/MV)", "TARGET_OBJ_TYPE"),
            ("What is the Transform Query?", "TRANSFORM_QUERY"),
            ("What are the Generic Scripts?", "GENERIC_SCRIPTS"),
            ("What is the source primary key?", "SOURCE_PK"),
            ("What is the target primary key?", "TARGET_PK"),
            ("What is the Load Type? (FULL/DELTA/SCD)", "LOAD_TYPE"),
            ("What is the Partition Method?", "PARTITION_METHOD"),
            ("What is the Partition or Index?", "PARTITION_OR_INDEX"),
            ("What are the custom script parameters?", "CUSTOM_SCRIPT_PARAMS"),
            ("What are the retention details?", "RETENTION_DETAILS"),
        ],
    }

    # --- Conversation Logic ---
    if st.session_state.ai_state["step"] == "start":
        initial_message = "Hello! I'm your pipeline creation assistant. Which layer do you want to create? (L0, L1, or L2)"
        st.session_state.messages.append({"role": "assistant", "content": initial_message})
        st.session_state.ai_state["step"] = "get_layer"

    # Display chat messages from history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Handle user input
    if prompt := st.chat_input("Enter your response here"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Process the response based on the current state
        with st.chat_message("assistant"):
            if st.session_state.ai_state["step"] == "get_layer":
                if prompt.upper() in question_maps:
                    st.session_state.ai_state["pipeline_data"]["ETL_LAYER"] = prompt.upper()
                    st.session_state.ai_state["pipeline_data"]["layer"] = prompt.upper()
                    st.session_state.ai_state["questions"] = question_maps[prompt.upper()]
                    st.session_state.ai_state["step"] = "collect_data"
                    
                    next_question = st.session_state.ai_state["questions"][st.session_state.ai_state["current_question_index"]]
                    st.markdown(next_question[0])
                    st.session_state.messages.append({"role": "assistant", "content": next_question[0]})
                else:
                    st.markdown("Please choose a valid layer: L0, L1, or L2.")
                    st.session_state.messages.append({"role": "assistant", "content": "Please choose a valid layer: L0, L1, or L2."})

            elif st.session_state.ai_state["step"] == "collect_data":
                question_tuple = st.session_state.ai_state["questions"][st.session_state.ai_state["current_question_index"]]
                field_name = question_tuple[1]
                
                # Store the user's response
                st.session_state.ai_state["pipeline_data"][field_name] = prompt

                # Move to the next question
                st.session_state.ai_state["current_question_index"] += 1
                
                if st.session_state.ai_state["current_question_index"] < len(st.session_state.ai_state["questions"]):
                    next_question_tuple = st.session_state.ai_state["questions"][st.session_state.ai_state["current_question_index"]]
                    st.markdown(next_question_tuple[0])
                    st.session_state.messages.append({"role": "assistant", "content": next_question_tuple[0]})
                else:
                    # All questions answered, save to database
                    with st.spinner("Saving data to the database..."):
                        database.save_pipeline_data(st.session_state.ai_state["pipeline_data"])
                    
                    st.markdown("All data collected! The new pipeline has been saved.")
                    st.session_state.messages.append({"role": "assistant", "content": "All data collected! The new pipeline has been saved."})
                    st.session_state.ai_state["step"] = "done"

            elif st.session_state.ai_state["step"] == "done":
                st.markdown("You're all set! Do you want to create another pipeline? (yes/no)")
                if prompt.lower() == "yes":
                    st.session_state.ai_state["step"] = "start"
                    st.session_state.messages = []
                    st.rerun()
                else:
                    st.markdown("Okay, goodbye!")
            
            elif st.session_state.ai_state["step"] == "api_response":
                # For an API-driven conversation, you would process the prompt here
                try:
                    response = model.generate_content(prompt)
                    st.markdown(response.text)
                    st.session_state.messages.append({"role": "assistant", "content": response.text})
                except Exception as e:
                    st.markdown(f"An error occurred with the API: {e}")
                    st.session_state.messages.append({"role": "assistant", "content": f"An error occurred with the API: {e}"})