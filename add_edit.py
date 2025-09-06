# # import streamlit as st
# # import uuid
# # import database
# # import datetime

# # def show():
# #     """Main function to display the application UI."""
# #     if 'form_visible' not in st.session_state:
# #         st.session_state['form_visible'] = False
    
# #     if 'current_pipeline_layer' not in st.session_state:
# #         st.session_state['current_pipeline_layer'] = "L0"
    
# #     if 'edit_pipeline_id' not in st.session_state:
# #         st.session_state['edit_pipeline_id'] = None

# #     # if st.session_state.form_visible:
# #     #     if st.button("← Back to Dashboard"):
# #     #         st.session_state.form_visible = False
# #     #         st.session_state.edit_pipeline_id = None
# #     #         st.rerun()
            
# #     #     current_pipeline = database.get_pipeline_by_id(st.session_state.edit_pipeline_id) if st.session_state.edit_pipeline_id else {}
        
# #     #     pipeline_id_value = current_pipeline.get('DATA_FLOW_GROUP_ID', str(uuid.uuid4().hex[:8]))
# #     #     business_unit_value = current_pipeline.get('BUSINESS_UNIT', '')
# #     #     owner_value = current_pipeline.get('PRODUCT_OWNER', '')
        
# #     #     st.subheader("Create Pipeline Metadata")
        
# #     #     layer_options = ["L0 Raw Layer", "L1 Curated Layer", "L2 Data Product Layer"]
# #     #     layer_map = {"L0": 0, "L1": 1, "L2": 2}
# #     #     selected_layer_index = layer_map.get(current_pipeline.get('ETL_LAYER', st.session_state.current_pipeline_layer), 0)
        
# #     #     # FIX: The selectbox's value is now directly used to update the session state
# #     #     selected_layer = st.selectbox(
# #     #         "Select Pipeline Type/Layer",
# #     #         layer_options,
# #     #         index=selected_layer_index,
# #     #         key='layer_selector'
# #     #     )
# #     #     st.session_state.current_pipeline_layer = selected_layer.split(" ")[0]
# #     #     current_layer = st.session_state.current_pipeline_layer


# #     if st.session_state.form_visible:
# #         if st.button("← Back to Dashboard"):
# #             st.session_state.form_visible = False
# #             st.session_state.edit_pipeline_id = None
# #             st.rerun()
            
# #         current_pipeline = database.get_pipeline_by_id(st.session_state.edit_pipeline_id) if st.session_state.edit_pipeline_id else {}
        
# #         pipeline_id_value = current_pipeline.get('DATA_FLOW_GROUP_ID', str(uuid.uuid4().hex[:8]))
# #         business_unit_value = current_pipeline.get('BUSINESS_UNIT', '')
# #         owner_value = current_pipeline.get('PRODUCT_OWNER', '')
        
# #         st.subheader("Create Pipeline Metadata")
        
# #         layer_options = ["L0 Raw Layer", "L1 Curated Layer", "L2 Data Product Layer"]
# #         layer_map = {"L0": 0, "L1": 1, "L2": 2}
# #         selected_layer_index = layer_map.get(current_pipeline.get('ETL_LAYER', st.session_state.current_pipeline_layer), 0)
        
# #         # It's now a stable input that simply reflects the state.
# #         selected_layer = st.selectbox(
# #             "Select Pipeline Type/Layer",
# #             layer_options,
# #             index=selected_layer_index
# #         )
# #         current_layer = selected_layer.split(" ")[0]


# #         with st.form("pipeline_form"):
# #             pipeline_id = st.text_input("Pipeline ID *", value=pipeline_id_value, disabled=bool(st.session_state.edit_pipeline_id))
# #             pipeline_name = st.text_input("Pipeline Name *", value=current_pipeline.get('DATA_FLOW_GROUP_ID', ''))
# #             business_unit = st.text_input("Business Unit", value=business_unit_value)
# #             product_owner = st.text_input("Product Owner (e.g., your_name@company.com)", value=owner_value, placeholder="e.g., jane.doe@company.com")
            
# #             form_data = {
# #                 "id": pipeline_id, 
# #                 "DATA_FLOW_GROUP_ID": pipeline_name,
# #                 "layer": current_layer,
# #                 "BUSINESS_UNIT": business_unit,
# #                 "PRODUCT_OWNER": product_owner,
# #                 "status": "draft",
# #                 "INSERTED_TS": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
# #                 "UPDATED_TS": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
# #                 "IS_ACTIVE": 'Y'
# #             }
            
# #             # Layer-specific sections
# #             if current_layer == "L0":
# #                 st.markdown("Raw layer with Delta Live Tables, data quality rules, and autoloader")
                
# #                 with st.container(border=True):
# #                     st.subheader("General Information")
# #                     col1, col2 = st.columns(2)
# #                     with col1:
# #                         form_data["TRIGGER_TYPE"] = st.selectbox("Trigger type *", ["DLT", "JOB"], index=["DLT", "JOB"].index(current_pipeline.get('TRIGGER_TYPE', "DLT")))
# #                         form_data["ETL_LAYER"] = st.text_input("ETL Layer *", value=current_pipeline.get('ETL_LAYER', ''))
# #                         form_data["DATA_SME"] = st.text_input("Data SME *", value=current_pipeline.get('DATA_SME', ''))
# #                         form_data["INGESTION_MODE"] = st.text_input("Ingestion Mode *", value=current_pipeline.get('INGESTION_MODE', ''))
# #                         form_data["INGESTION_BUCKET"] = st.text_input("Ingestion bucket", value=current_pipeline.get('INGESTION_BUCKET', ''))
# #                         form_data["SPARK_CONFIGS"] = st.text_input("Spark configs", value=current_pipeline.get('SPARK_CONFIGS', ''))
# #                         form_data["WARNING_THRESHOLD_MINS"] = st.text_input("Warning threshold(minutes) *", value=current_pipeline.get('WARNING_THRESHOLD_MINS', '0'))
# #                         form_data["WARNING_DL_GROUP"] = st.text_input("Warning DL group *", value=current_pipeline.get('WARNING_DL_GROUP', ''))
# #                         form_data["min_version"] = st.number_input("Min version *", value=float(current_pipeline.get('min_version', 0.0)))
# #                         form_data["max_version"] = st.number_input("Max version *", value=float(current_pipeline.get('max_version', 0.0)))
# #                         form_data["INSERTED_BY"] = st.text_input("Inserted By", value=current_pipeline.get('INSERTED_BY', ''))
# #                         form_data["UPDATED_BY"] = st.text_input("Updated By", value=current_pipeline.get('UPDATED_BY', ''))
# #                     with col2:
# #                         form_data["BUSINESS_OBJECT_NAME"] = st.text_input("Business Object Name", value=current_pipeline.get('BUSINESS_OBJECT_NAME', ''))
# #                         form_data["COMPUTE_CLASS"] = st.selectbox("Compute class *", ["Small", "Medium", "Large", "X-large"], index=["Small", "Medium", "Large", "X-large"].index(current_pipeline.get('COMPUTE_CLASS', "Small")))
# #                         form_data["COMPUTE_CLASS_DEV"] = st.selectbox("Compute class Dev *", ["Small", "Medium", "Large", "X-large"], index=["Small", "Medium", "Large", "X-large"].index(current_pipeline.get('COMPUTE_CLASS_DEV', "Small")))
# #                         form_data["LOB"] = st.text_input("LOB", value=current_pipeline.get('LOB', ''))
# #                         form_data["COST_CENTER"] = st.text_input("Cost center", value=current_pipeline.get('COST_CENTER', ''))
                        
# #                 with st.container(border=True):
# #                     st.subheader("Source Configuration")
# #                     col1, col2 = st.columns(2)
# #                     with col1:
# #                         form_data["SOURCE"] = st.text_input("Source *", value=current_pipeline.get('SOURCE', ''))
# #                         form_data["SOURCE_OBJ_NAME"] = st.text_input("Source object name *", value=current_pipeline.get('SOURCE_OBJ_NAME', ''))
# #                         form_data["STORAGE_TYPE"] = st.selectbox("Storage type *", ["R", "C"], index=["R", "C"].index(current_pipeline.get('STORAGE_TYPE', "R")))
# #                         form_data["DELIMETER"] = st.text_input("Delimeter", value=current_pipeline.get('DELIMETER', ''))
# #                     with col2:
# #                         form_data["SOURCE_OBJ_SCHEMA"] = st.text_input("Source schema *", value=current_pipeline.get('SOURCE_OBJ_SCHEMA', ''))
# #                         form_data["INPUT_FILE_FORMAT"] = st.text_input("Input file format *", value=current_pipeline.get('INPUT_FILE_FORMAT', ''))
# #                         form_data["CUSTOM_SCHEMA"] = st.text_area("Custom schema", value=current_pipeline.get('CUSTOM_SCHEMA', ''))
                
# #                 with st.container(border=True):
# #                     st.subheader("Data quality & processing")
# #                     form_data["DQ_LOGIC"] = st.text_area("DQ Logic *", value=current_pipeline.get('DQ_LOGIC', ''))
# #                     form_data["CDC_LOGIC"] = st.text_area("CDC Logic *", value=current_pipeline.get('CDC_LOGIC', ''))
# #                     form_data["TRANSFORM_QUERY"] = st.text_area("Transform query *", value=current_pipeline.get('TRANSFORM_QUERY', ''))
                
# #                 with st.container(border=True):
# #                     st.subheader("Target configuration")
# #                     col1, col2 = st.columns(2)
# #                     with col1:
# #                         form_data["LOAD_TYPE"] = st.selectbox("Load type *", ["FULL", "DELTA"], index=["FULL", "DELTA"].index(current_pipeline.get('LOAD_TYPE', "FULL")))
# #                         form_data["PRESTAG_FLAG"] = st.selectbox("Prestag flag *", ["Y", "N"], index=["Y", "N"].index(current_pipeline.get('PRESTAG_FLAG', "Y")))
# #                         form_data["PARTITION"] = st.text_input("Partition", value=current_pipeline.get('PARTITION', ''))
                        
# #                         # New Lift & Shift section
# #                         st.subheader("Lift & Shift")
# #                         form_data["LS_FLAG"] = st.selectbox("LS Flag", ["Y", "N"], index=["Y", "N"].index(current_pipeline.get('LS_FLAG', "N")))
# #                         form_data["LS_DETAIL"] = st.text_area("LS Detail", value=current_pipeline.get('LS_DETAIL', ''))

# #                 required_fields = ["id", "DATA_FLOW_GROUP_ID", "TRIGGER_TYPE", "ETL_LAYER", "COMPUTE_CLASS", "COMPUTE_CLASS_DEV", "DATA_SME", "PRODUCT_OWNER", "WARNING_THRESHOLD_MINS", "WARNING_DL_GROUP", "min_version", "max_version", "SOURCE", "SOURCE_OBJ_SCHEMA", "SOURCE_OBJ_NAME", "INPUT_FILE_FORMAT", "STORAGE_TYPE", "DQ_LOGIC", "CDC_LOGIC", "TRANSFORM_QUERY", "LOAD_TYPE", "PRESTAG_FLAG", "INGESTION_MODE", "LS_FLAG", "LOB"]

# #             elif current_layer in ["L1", "L2"]:
# #                 if current_layer == "L1":
# #                     st.markdown("Curated layer with target configuration, data management, and transformation logic")
# #                 else:
# #                     st.markdown("Data Product layer with business logic, aggregations, and consumption datasets")

# #                 with st.container(border=True):
# #                     st.subheader("General Information")
# #                     col1, col2 = st.columns(2)
# #                     with col1:
# #                         form_data["TRIGGER_TYPE"] = st.selectbox("Trigger type *", ["DLT", "JOB"], index=["DLT", "JOB"].index(current_pipeline.get('TRIGGER_TYPE', "DLT")))
# #                         form_data["ETL_LAYER"] = st.text_input("ETL Layer *", value=current_pipeline.get('ETL_LAYER', ''))
# #                         form_data["DATA_SME"] = st.text_input("Data SME *", value=current_pipeline.get('DATA_SME', ''))
# #                         form_data["INGESTION_MODE"] = st.text_input("Ingestion Mode *", value=current_pipeline.get('INGESTION_MODE', ''))
# #                         form_data["SPARK_CONFIGS"] = st.text_input("Spark configs", value=current_pipeline.get('SPARK_CONFIGS', ''))
# #                         form_data["WARNING_THRESHOLD_MINS"] = st.text_input("Warning threshold(minutes) *", value=current_pipeline.get('WARNING_THRESHOLD_MINS', '0'))
# #                         form_data["WARNING_DL_GROUP"] = st.text_input("Warning DL group *", value=current_pipeline.get('WARNING_DL_GROUP', ''))
# #                         form_data["min_version"] = st.number_input("Min version *", value=float(current_pipeline.get('min_version', 0.0)))
# #                         form_data["max_version"] = st.number_input("Max version *", value=float(current_pipeline.get('max_version', 0.0)))
# #                         form_data["INSERTED_BY"] = st.text_input("Inserted By", value=current_pipeline.get('INSERTED_BY', ''))
# #                         form_data["UPDATED_BY"] = st.text_input("Updated By", value=current_pipeline.get('UPDATED_BY', ''))
# #                     with col2:
# #                         form_data["BUSINESS_OBJECT_NAME"] = st.text_input("Business Object Name", value=current_pipeline.get('BUSINESS_OBJECT_NAME', ''))
# #                         form_data["COMPUTE_CLASS"] = st.selectbox("Compute class *", ["Small", "Medium", "Large", "X-large"], index=["Small", "Medium", "Large", "X-large"].index(current_pipeline.get('COMPUTE_CLASS', "Small")))
# #                         form_data["COMPUTE_CLASS_DEV"] = st.selectbox("Compute class Dev *", ["Small", "Medium", "Large", "X-large"], index=["Small", "Medium", "Large", "X-large"].index(current_pipeline.get('COMPUTE_CLASS_DEV', "Small")))
# #                         form_data["COST_CENTER"] = st.text_input("Cost center", value=current_pipeline.get('COST_CENTER', ''))
# #                         form_data["LOB"] = st.text_input("LOB *", value=current_pipeline.get('LOB', ''))
                
# #                 with st.container(border=True):
# #                     st.subheader("Target configuration")
# #                     col1, col2 = st.columns(2)
# #                     with col1:
# #                         form_data["TARGET_OBJ_SCHEMA"] = st.text_input("Target schema *", value=current_pipeline.get('TARGET_OBJ_SCHEMA', ''))
# #                         priority_options = ["Low", "Medium", "High", "Critical"]
# #                         try:
# #                             priority_index = priority_options.index(current_pipeline.get('PRIORITY', 'Medium') or 'Medium')
# #                         except ValueError:
# #                             priority_index = 1
# #                         form_data["PRIORITY"] = st.selectbox("Priority *", priority_options, index=priority_index)
# #                         form_data["TRANSFORM_QUERY"] = st.text_area("Transform query *", value=current_pipeline.get('TRANSFORM_QUERY', ''))
# #                         form_data["SOURCE_PK"] = st.text_input("Source PK", value=current_pipeline.get('SOURCE_PK', ''))
# #                     with col2:
# #                         form_data["TARGET_OBJ_NAME"] = st.text_input("Target name *", value=current_pipeline.get('TARGET_OBJ_NAME', ''))
# #                         target_obj_options = ["Table", "MV"]
# #                         try:
# #                             target_obj_index = target_obj_options.index(current_pipeline.get('TARGET_OBJ_TYPE', 'Table') or 'Table')
# #                         except ValueError:
# #                             target_obj_index = 0
# #                         form_data["TARGET_OBJ_TYPE"] = st.selectbox("Target object type *", target_obj_options, index=target_obj_index)
# #                         form_data["GENERIC_SCRIPTS"] = st.text_input("Generic scripts", value=current_pipeline.get('GENERIC_SCRIPTS', ''))
# #                         form_data["TARGET_PK"] = st.text_input("Target PK", value=current_pipeline.get('TARGET_PK', ''))

# #                 with st.container(border=True):
# #                     st.subheader("Data Management")
# #                     col1, col2 = st.columns(2)
# #                     with col1:
# #                         load_type_options = ["FULL", "DELTA", "SCD"]
# #                         try:
# #                             load_type_index = load_type_options.index(current_pipeline.get('LOAD_TYPE', "FULL") or "FULL")
# #                         except ValueError:
# #                             load_type_index = 0
# #                         form_data["LOAD_TYPE"] = st.selectbox("Load type *", load_type_options, index=load_type_index)
# #                         partition_method_options = ["Partition", "Liquid cluster"]
# #                         try:
# #                             partition_method_index = partition_method_options.index(current_pipeline.get('PARTITION_METHOD', 'Partition') or 'Partition')
# #                         except ValueError:
# #                             partition_method_index = 0
# #                         form_data["PARTITION_METHOD"] = st.selectbox("Partition method", partition_method_options, index=partition_method_index)
# #                         form_data["PARTITION_OR_INDEX"] = st.text_input("Partition or Index", value=current_pipeline.get('PARTITION_OR_INDEX', ''))
# #                         form_data["CUSTOM_SCRIPT_PARAMS"] = st.text_input("Custom script parameters", value=current_pipeline.get('CUSTOM_SCRIPT_PARAMS', ''))
# #                     with col2:
# #                         form_data["RETENTION_DETAILS"] = st.text_input("Retention details *", value=current_pipeline.get('RETENTION_DETAILS', ''))
                
# #                 required_fields = ["id", "DATA_FLOW_GROUP_ID", "TRIGGER_TYPE", "ETL_LAYER", "COMPUTE_CLASS", "COMPUTE_CLASS_DEV", "DATA_SME", "PRODUCT_OWNER", "WARNING_THRESHOLD_MINS", "WARNING_DL_GROUP", "min_version", "max_version", "LOB", "TARGET_OBJ_SCHEMA", "PRIORITY", "TARGET_OBJ_TYPE", "TARGET_OBJ_NAME", "TRANSFORM_QUERY", "LOAD_TYPE", "RETENTION_DETAILS", "INGESTION_MODE"]
                
# #             submitted = st.form_submit_button("Save Draft", type="primary")
# #             if submitted:
# #                 is_valid = True
# #                 for field in required_fields:
# #                     if not form_data.get(field):
# #                         st.error(f"Please fill in all required fields marked with an asterisk (*). Missing field: '{field}'")
# #                         is_valid = False
# #                         break
                
# #                 if is_valid:
# #                     database.save_pipeline_data(form_data)
# #                     st.session_state.form_visible = False
# #                     st.session_state.edit_pipeline_id = None
# #                     st.rerun()

# #     else:
# #         # Dashboard view
# #         st.subheader("Quick Actions")
# #         st.write("Start creating a new pipeline or choose from templates")

# #         col1, col2, col3 = st.columns(3)
# #         with col1:
# #             st.container(border=True, height=120).markdown(f"""### Raw (L0) Layer\nRaw layer...""")
# #             if st.button("Create Raw Pipeline", key="create_raw", use_container_width=True):
# #                 st.session_state.edit_pipeline_id = None
# #                 st.session_state.current_pipeline_layer = "L0"
# #                 st.session_state.form_visible = True
# #                 st.rerun()
# #         with col2:
# #             st.container(border=True, height=120).markdown(f"""### Curated (L1) Layer\nCurated layer...""")
# #             if st.button("Create Curated Pipeline", key="create_curated", use_container_width=True):
# #                 st.session_state.edit_pipeline_id = None
# #                 st.session_state.current_pipeline_layer = "L1"
# #                 st.session_state.form_visible = True
# #                 st.rerun()
# #         with col3:
# #             st.container(border=True, height=120).markdown(f"""### Data Product (L2) Layer\nData Product layer...""")
# #             if st.button("Create Data Product Pipeline", key="create_data_product", use_container_width=True):
# #                 st.session_state.edit_pipeline_id = None
# #                 st.session_state.current_pipeline_layer = "L2"
# #                 st.session_state.form_visible = True
# #                 st.rerun()

# #         st.subheader("Recent Activity")
# #         st.write("Recently modified pipelines across all layers")

# #         pipelines = database.get_all_pipelines()
# #         if not pipelines:
# #             st.info("No pipelines found. Create one to get started!")
# #         else:
# #             for p in pipelines:
# #                 col1, col2 = st.columns([4, 1])
# #                 with col1:
# #                     st.markdown(f"**{p.get('DATA_FLOW_GROUP_ID', 'N/A')}**")
# #                     st.markdown(f"*{p.get('BUSINESS_UNIT', 'N/A')}* • Updated {p.get('UPDATED_TS', 'N/A')}")
# #                 with col2:
# #                     if st.button("Edit", key=f"edit_{p['id']}"):
# #                         st.session_state.edit_pipeline_id = p['id']
# #                         st.session_state.current_pipeline_layer = p['ETL_LAYER']
# #                         st.session_state.form_visible = True
# #                         st.rerun()
# #                 st.markdown("---")


import streamlit as st
import uuid
import database
import datetime

def show():
    """Main function to display the application UI."""
    if 'form_visible' not in st.session_state:
        st.session_state['form_visible'] = False
    
    if 'current_pipeline_layer' not in st.session_state:
        st.session_state['current_pipeline_layer'] = "L0"
    
    if 'edit_pipeline_id' not in st.session_state:
        st.session_state['edit_pipeline_id'] = None

    if st.session_state.form_visible:
        if st.button("← Back to Dashboard"):
            st.session_state.form_visible = False
            st.session_state.edit_pipeline_id = None
            st.rerun()
            
        current_pipeline = database.get_pipeline_by_id(st.session_state.edit_pipeline_id) if st.session_state.edit_pipeline_id else {}
        
        pipeline_id_value = current_pipeline.get('DATA_FLOW_GROUP_ID', str(uuid.uuid4().hex[:8]))
        business_unit_value = current_pipeline.get('BUSINESS_UNIT', '')
        product_owner_value = current_pipeline.get('PRODUCT_OWNER', '')
        
        st.subheader("Create Pipeline Metadata")
        
        layer_options = ["L0 Raw Layer", "L1 Curated Layer", "L2 Data Product Layer"]
        layer_map = {"L0": 0, "L1": 1, "L2": 2}
        selected_layer_index = layer_map.get(current_pipeline.get('ETL_LAYER', st.session_state.current_pipeline_layer), 0)
        
        selected_layer = st.selectbox(
            "Select Pipeline Type/Layer",
            layer_options,
            index=selected_layer_index,
            key='layer_selector'
        )
        st.session_state.current_pipeline_layer = selected_layer.split(" ")[0]
        current_layer = selected_layer.split(" ")[0]

        with st.form("pipeline_form"):
            pipeline_id = st.text_input("Pipeline ID *", value=pipeline_id_value, disabled=bool(st.session_state.edit_pipeline_id))
            pipeline_name = st.text_input("Pipeline Name *", value=current_pipeline.get('DATA_FLOW_GROUP_ID', ''))
            business_unit = st.text_input("Business Unit", value=business_unit_value)
            product_owner = st.text_input("Product Owner (e.g., your_name@company.com)", value=product_owner_value, placeholder="e.g., jane.doe@company.com")
            
            form_data = {
                "id": pipeline_id, 
                "DATA_FLOW_GROUP_ID": pipeline_name,
                "layer": current_layer,
                "BUSINESS_UNIT": business_unit,
                "PRODUCT_OWNER": product_owner,
                "INSERTED_TS": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "UPDATED_TS": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "IS_ACTIVE": 'Y'
            }
            
            if current_layer == "L0":
                st.markdown("Raw layer with Delta Live Tables, data quality rules, and autoloader")
                
                with st.container(border=True):
                    st.subheader("General Information")
                    col1, col2 = st.columns(2)
                    with col1:
                        form_data["TRIGGER_TYPE"] = st.selectbox("Trigger type *", ["DLT", "JOB"], index=["DLT", "JOB"].index(current_pipeline.get('TRIGGER_TYPE', "DLT")))
                        form_data["ETL_LAYER"] = st.text_input("ETL Layer *", value=current_pipeline.get('ETL_LAYER', ''))
                        form_data["DATA_SME"] = st.text_input("Data SME *", value=current_pipeline.get('DATA_SME', ''))
                        form_data["INGESTION_MODE"] = st.text_input("Ingestion Mode *", value=current_pipeline.get('INGESTION_MODE', ''))
                        form_data["INGESTION_BUCKET"] = st.text_input("Ingestion bucket", value=current_pipeline.get('INGESTION_BUCKET', ''))
                        form_data["SPARK_CONFIGS"] = st.text_input("Spark configs", value=current_pipeline.get('SPARK_CONFIGS', ''))
                        form_data["WARNING_THRESHOLD_MINS"] = st.number_input("Warning threshold(minutes) *", min_value=0, value=int(current_pipeline.get('WARNING_THRESHOLD_MINS', 0)))
                        form_data["WARNING_DL_GROUP"] = st.text_input("Warning DL group *", value=current_pipeline.get('WARNING_DL_GROUP', ''))
                        form_data["min_version"] = st.number_input("Min version *", value=float(current_pipeline.get('min_version', 0.0)))
                        form_data["max_version"] = st.number_input("Max version *", value=float(current_pipeline.get('max_version', 0.0)))
                        form_data["INSERTED_BY"] = st.text_input("Inserted By", value=current_pipeline.get('INSERTED_BY', ''))
                        form_data["UPDATED_BY"] = st.text_input("Updated By", value=current_pipeline.get('UPDATED_BY', ''))
                    with col2:
                        form_data["BUSINESS_OBJECT_NAME"] = st.text_input("Business Object Name", value=current_pipeline.get('BUSINESS_OBJECT_NAME', ''))
                        form_data["COMPUTE_CLASS"] = st.selectbox("Compute class *", ["Small", "Medium", "Large", "X-large"], index=["Small", "Medium", "Large", "X-large"].index(current_pipeline.get('COMPUTE_CLASS', "Small")))
                        form_data["COMPUTE_CLASS_DEV"] = st.selectbox("Compute class Dev *", ["Small", "Medium", "Large", "X-large"], index=["Small", "Medium", "Large", "X-large"].index(current_pipeline.get('COMPUTE_CLASS_DEV', "Small")))
                        form_data["COST_CENTER"] = st.text_input("Cost center", value=current_pipeline.get('COST_CENTER', ''))
                        
                with st.container(border=True):
                    st.subheader("Source Configuration")
                    col1, col2 = st.columns(2)
                    with col1:
                        form_data["SOURCE"] = st.text_input("Source *", value=current_pipeline.get('SOURCE', ''))
                        form_data["SOURCE_OBJ_NAME"] = st.text_input("Source object name *", value=current_pipeline.get('SOURCE_OBJ_NAME', ''))
                        form_data["STORAGE_TYPE"] = st.selectbox("Storage type *", ["R", "C"], index=["R", "C"].index(current_pipeline.get('STORAGE_TYPE', "R")))
                        form_data["DELIMETER"] = st.text_input("Delimeter", value=current_pipeline.get('DELIMETER', ''))
                    with col2:
                        form_data["SOURCE_OBJ_SCHEMA"] = st.text_input("Source schema *", value=current_pipeline.get('SOURCE_OBJ_SCHEMA', ''))
                        form_data["INPUT_FILE_FORMAT"] = st.text_input("Input file format *", value=current_pipeline.get('INPUT_FILE_FORMAT', ''))
                        form_data["CUSTOM_SCHEMA"] = st.text_area("Custom schema", value=current_pipeline.get('CUSTOM_SCHEMA', ''))
                        form_data["LOB"] = st.text_input("LOB", value=current_pipeline.get('LOB', ''))
                
                with st.container(border=True):
                    st.subheader("Data quality & processing")
                    form_data["DQ_LOGIC"] = st.text_area("DQ Logic *", value=current_pipeline.get('DQ_LOGIC', ''))
                    form_data["CDC_LOGIC"] = st.text_area("CDC Logic *", value=current_pipeline.get('CDC_LOGIC', ''))
                    form_data["TRANSFORM_QUERY"] = st.text_area("Transform query *", value=current_pipeline.get('TRANSFORM_QUERY', ''))
                
                with st.container(border=True):
                    st.subheader("Target configuration")
                    col1, col2 = st.columns(2)
                    with col1:
                        form_data["LOAD_TYPE"] = st.selectbox("Load type *", ["FULL", "DELTA"], index=["FULL", "DELTA"].index(current_pipeline.get('LOAD_TYPE', "FULL")))
                        form_data["PRESTAG_FLAG"] = st.selectbox("Prestag flag *", ["Y", "N"], index=["Y", "N"].index(current_pipeline.get('PRESTAG_FLAG', "Y")))
                        form_data["PARTITION"] = st.text_input("Partition", value=current_pipeline.get('PARTITION', ''))
                        
                        st.subheader("Lift & Shift")
                        form_data["LS_FLAG"] = st.selectbox("LS Flag", ["Y", "N"], index=["Y", "N"].index(current_pipeline.get('LS_FLAG', "N")))
                        form_data["LS_DETAIL"] = st.text_area("LS Detail", value=current_pipeline.get('LS_DETAIL', ''))

                required_fields = ["id", "DATA_FLOW_GROUP_ID", "TRIGGER_TYPE", "ETL_LAYER", "COMPUTE_CLASS", "COMPUTE_CLASS_DEV", "DATA_SME", "PRODUCT_OWNER", "WARNING_THRESHOLD_MINS", "WARNING_DL_GROUP", "min_version", "max_version", "SOURCE", "SOURCE_OBJ_SCHEMA", "SOURCE_OBJ_NAME", "INPUT_FILE_FORMAT", "STORAGE_TYPE", "DQ_LOGIC", "CDC_LOGIC", "TRANSFORM_QUERY", "LOAD_TYPE", "PRESTAG_FLAG", "INGESTION_MODE", "LS_FLAG", "LOB", "PARTITION"]

            elif current_layer in ["L1", "L2"]:
                if current_layer == "L1":
                    st.markdown("Curated layer with target configuration, data management, and transformation logic")
                else:
                    st.markdown("Data Product layer with business logic, aggregations, and consumption datasets")

                with st.container(border=True):
                    st.subheader("General Information")
                    col1, col2 = st.columns(2)
                    with col1:
                        form_data["TRIGGER_TYPE"] = st.selectbox("Trigger type *", ["DLT", "JOB"], index=["DLT", "JOB"].index(current_pipeline.get('TRIGGER_TYPE', "DLT")))
                        form_data["ETL_LAYER"] = st.text_input("ETL Layer *", value=current_pipeline.get('ETL_LAYER', ''))
                        form_data["DATA_SME"] = st.text_input("Data SME *", value=current_pipeline.get('DATA_SME', ''))
                        form_data["INGESTION_MODE"] = st.text_input("Ingestion Mode *", value=current_pipeline.get('INGESTION_MODE', ''))
                        form_data["SPARK_CONFIGS"] = st.text_input("Spark configs", value=current_pipeline.get('SPARK_CONFIGS', ''))
                        form_data["WARNING_THRESHOLD_MINS"] = st.number_input("Warning threshold(minutes) *", min_value=0, value=int(current_pipeline.get('WARNING_THRESHOLD_MINS', 0)))
                        form_data["WARNING_DL_GROUP"] = st.text_input("Warning DL group *", value=current_pipeline.get('WARNING_DL_GROUP', ''))
                        form_data["min_version"] = st.number_input("Min version *", value=float(current_pipeline.get('min_version', 0.0)))
                        form_data["max_version"] = st.number_input("Max version *", value=float(current_pipeline.get('max_version', 0.0)))
                        form_data["INSERTED_BY"] = st.text_input("Inserted By", value=current_pipeline.get('INSERTED_BY', ''))
                        form_data["UPDATED_BY"] = st.text_input("Updated By", value=current_pipeline.get('UPDATED_BY', ''))
                    with col2:
                        form_data["BUSINESS_OBJECT_NAME"] = st.text_input("Business Object Name", value=current_pipeline.get('BUSINESS_OBJECT_NAME', ''))
                        form_data["COMPUTE_CLASS"] = st.selectbox("Compute class *", ["Small", "Medium", "Large", "X-large"], index=["Small", "Medium", "Large", "X-large"].index(current_pipeline.get('COMPUTE_CLASS', "Small")))
                        form_data["COMPUTE_CLASS_DEV"] = st.selectbox("Compute class Dev *", ["Small", "Medium", "Large", "X-large"], index=["Small", "Medium", "Large", "X-large"].index(current_pipeline.get('COMPUTE_CLASS_DEV', "Small")))
                        form_data["COST_CENTER"] = st.text_input("Cost center", value=current_pipeline.get('COST_CENTER', ''))
                
                with st.container(border=True):
                    st.subheader("Target configuration")
                    col1, col2 = st.columns(2)
                    with col1:
                        form_data["TARGET_OBJ_SCHEMA"] = st.text_input("Target schema *", value=current_pipeline.get('TARGET_OBJ_SCHEMA', ''))
                        priority_options = ["Low", "Medium", "High", "Critical"]
                        try:
                            priority_index = priority_options.index(current_pipeline.get('PRIORITY', 'Medium') or 'Medium')
                        except ValueError:
                            priority_index = 1
                        form_data["PRIORITY"] = st.selectbox("Priority *", priority_options, index=priority_index)
                        form_data["TRANSFORM_QUERY"] = st.text_area("Transform query *", value=current_pipeline.get('TRANSFORM_QUERY', ''))
                        form_data["SOURCE_PK"] = st.text_input("Source PK", value=current_pipeline.get('SOURCE_PK', ''))
                    with col2:
                        form_data["TARGET_OBJ_NAME"] = st.text_input("Target name *", value=current_pipeline.get('TARGET_OBJ_NAME', ''))
                        target_obj_options = ["Table", "MV"]
                        try:
                            target_obj_index = target_obj_options.index(current_pipeline.get('TARGET_OBJ_TYPE', 'Table') or 'Table')
                        except ValueError:
                            target_obj_index = 0
                        form_data["TARGET_OBJ_TYPE"] = st.selectbox("Target object type *", target_obj_options, index=target_obj_index)
                        form_data["GENERIC_SCRIPTS"] = st.text_input("Generic scripts", value=current_pipeline.get('GENERIC_SCRIPTS', ''))
                        form_data["TARGET_PK"] = st.text_input("Target PK", value=current_pipeline.get('TARGET_PK', ''))
                        form_data["LOB"] = st.text_input("LOB *", value=current_pipeline.get('LOB', ''))

                with st.container(border=True):
                    st.subheader("Data Management")
                    col1, col2 = st.columns(2)
                    with col1:
                        load_type_options = ["FULL", "DELTA", "SCD"]
                        try:
                            load_type_index = load_type_options.index(current_pipeline.get('LOAD_TYPE', "FULL") or "FULL")
                        except ValueError:
                            load_type_index = 0
                        form_data["LOAD_TYPE"] = st.selectbox("Load type *", load_type_options, index=load_type_index)
                        partition_method_options = ["Partition", "Liquid cluster"]
                        try:
                            partition_method_index = partition_method_options.index(current_pipeline.get('PARTITION_METHOD', 'Partition') or 'Partition')
                        except ValueError:
                            partition_method_index = 0
                        form_data["PARTITION_METHOD"] = st.selectbox("Partition method", partition_method_options, index=partition_method_index)
                        form_data["PARTITION_OR_INDEX"] = st.text_input("Partition or Index", value=current_pipeline.get('PARTITION_OR_INDEX', ''))
                        form_data["CUSTOM_SCRIPT_PARAMS"] = st.text_input("Custom script parameters", value=current_pipeline.get('CUSTOM_SCRIPT_PARAMS', ''))
                    with col2:
                        form_data["RETENTION_DETAILS"] = st.text_input("Retention details *", value=current_pipeline.get('RETENTION_DETAILS', ''))
                
                required_fields = ["id", "DATA_FLOW_GROUP_ID", "TRIGGER_TYPE", "ETL_LAYER", "COMPUTE_CLASS", "COMPUTE_CLASS_DEV", "DATA_SME", "PRODUCT_OWNER", "WARNING_THRESHOLD_MINS", "WARNING_DL_GROUP", "min_version", "max_version", "LOB", "TARGET_OBJ_SCHEMA", "PRIORITY", "TARGET_OBJ_TYPE", "TARGET_OBJ_NAME", "TRANSFORM_QUERY", "LOAD_TYPE", "RETENTION_DETAILS", "INGESTION_MODE"]
                
            submitted = st.form_submit_button("Save Draft", type="primary")
            if submitted:
                is_valid = True
                for field in required_fields:
                    if not form_data.get(field):
                        st.error(f"Please fill in all required fields marked with an asterisk (*). Missing field: '{field}'")
                        is_valid = False
                        break
                
                if is_valid:
                    database.save_pipeline_data(form_data)
                    st.session_state.form_visible = False
                    st.session_state.edit_pipeline_id = None
                    st.rerun()

    else:
        st.subheader("Quick Actions")
        st.write("Start creating a new pipeline or choose from templates")

        col1, col2, col3 = st.columns(3)
        with col1:
            st.container(border=True, height=120).markdown(f"""### Raw (L0) Layer\nRaw layer...""")
            if st.button("Create Raw Pipeline", key="create_raw", use_container_width=True):
                st.session_state.edit_pipeline_id = None
                st.session_state.current_pipeline_layer = "L0"
                st.session_state.form_visible = True
                st.rerun()
        with col2:
            st.container(border=True, height=120).markdown(f"""### Curated (L1) Layer\nCurated layer...""")
            if st.button("Create Curated Pipeline", key="create_curated", use_container_width=True):
                st.session_state.edit_pipeline_id = None
                st.session_state.current_pipeline_layer = "L1"
                st.session_state.form_visible = True
                st.rerun()
        with col3:
            st.container(border=True, height=120).markdown(f"""### Data Product (L2) Layer\nData Product layer...""")
            if st.button("Create Data Product Pipeline", key="create_data_product", use_container_width=True):
                st.session_state.edit_pipeline_id = None
                st.session_state.current_pipeline_layer = "L2"
                st.session_state.form_visible = True
                st.rerun()

        st.subheader("Recent Activity")
        st.write("Recently modified pipelines across all layers")

        pipelines = database.get_all_pipelines()
        if not pipelines:
            st.info("No pipelines found. Create one to get started!")
        else:
            for p in pipelines:
                col1, col2 = st.columns([4, 1])
                with col1:
                    st.markdown(f"**{p.get('DATA_FLOW_GROUP_ID', 'N/A')}**")
                    st.markdown(f"*{p.get('BUSINESS_UNIT', 'N/A')}* • Updated {p.get('UPDATED_TS', 'N/A')}")
                with col2:
                    if st.button("Edit", key=f"edit_{p['id']}"):
                        st.session_state.edit_pipeline_id = p['id']
                        st.session_state.current_pipeline_layer = p['ETL_LAYER']
                        st.session_state.form_visible = True
                        st.rerun()
                st.markdown("---")


