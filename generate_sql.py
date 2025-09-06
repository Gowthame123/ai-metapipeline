import sqlite3
import uuid
import datetime

# --- Your Hardcoded Variables ---
# Use a new unique ID for each run to avoid primary key conflicts
entry_id = str(uuid.uuid4().hex[:8])

DATA_FLOW_GROUP_ID = 'example_pipeline_45'
BUSINESS_UNIT = 'Marketing'
PRODUCT_OWNER = 'john.doe@company.com'
TRIGGER_TYPE = 'JOB'
BUSINESS_OBJECT_NAME = 'customer_data'
ETL_LAYER = 'L0'  # Change to L0, L1, or L2
COMPUTE_CLASS = 'Large'
COMPUTE_CLASS_DEV = 'Medium'
DATA_SME = 'Data Team'
INGESTION_MODE = 'batch'
INGESTION_BUCKET = 's3://example-bucket/raw/'
SPARK_CONFIGS = '{"key": "value"}'
COST_CENTER = 'CC123'
WARNING_THRESHOLD_MINS = '60' # Changed to string to match schema
LOB = 'Consumer'
WARNING_DL_GROUP = 'alerts@company.com'
min_version = '1.0'
max_version = '2.0'
IS_ACTIVE = 'Y'
INSERTED_BY = 'script'
UPDATED_BY = 'script'

# --- Layer-specific variables (L0) ---
SOURCE = 'Source_System'
SOURCE_OBJ_SCHEMA = 'public'
SOURCE_OBJ_NAME = 'customers'
L0_LOAD_TYPE = 'FULL'
INPUT_FILE_FORMAT = 'csv'
STORAGE_TYPE = 'R'
DQ_LOGIC = 'NOT NULL on ID'
DELIMETER = ','
CUSTOM_SCHEMA = 'id int, name string'
CDC_LOGIC = 'full refresh'
L0_TRANSFORM_QUERY = 'SELECT * FROM raw_data'
PRESTAG_FLAG = 'Y'
PARTITION = 'load_date'
LS_FLAG = 'N'
LS_DETAIL = ''

# --- Layer-specific variables (L1/L2) ---
TARGET_OBJ_SCHEMA = 'curated'
TARGET_OBJ_NAME = 'curated_customers'
PRIORITY = '2' # Changed to string to match schema
TARGET_OBJ_TYPE = 'Table'
PB_TRANSFORM_QUERY = 'SELECT col1, col2 FROM raw_data'
GENERIC_SCRIPTS = 'script_v1.py'
SOURCE_PK = 'source_id'
TARGET_PK = 'target_id'
PB_LOAD_TYPE = 'SCD'
PARTITION_METHOD = 'Partition'
PARTITION_OR_INDEX = 'partition_by_date'
CUSTOM_SCRIPT_PARAMS = ''
RETENTION_DETAILS = '90_days'

# --- SQL Query Generation ---

# Insert statement for the header table (Corrected to match schema)
header_query = f"""
INSERT INTO data_flow_control_header (
    id, DATA_FLOW_GROUP_ID, BUSINESS_UNIT, PRODUCT_OWNER, TRIGGER_TYPE, 
    BUSINESS_OBJECT_NAME, ETL_LAYER, COMPUTE_CLASS, COMPUTE_CLASS_DEV, 
    DATA_SME, INGESTION_MODE, INGESTION_BUCKET, SPARK_CONFIGS, COST_CENTER, 
    WARNING_THRESHOLD_MINS, LOB, WARNING_DL_GROUP, min_version, max_version, 
    IS_ACTIVE, INSERTED_BY, UPDATED_BY, INSERTED_TS, UPDATED_TS
)
VALUES (
    '{entry_id}', '{DATA_FLOW_GROUP_ID}', '{BUSINESS_UNIT}', '{PRODUCT_OWNER}', 
    '{TRIGGER_TYPE}', '{BUSINESS_OBJECT_NAME}', '{ETL_LAYER}', '{COMPUTE_CLASS}', 
    '{COMPUTE_CLASS_DEV}', '{DATA_SME}', '{INGESTION_MODE}', '{INGESTION_BUCKET}', 
    '{SPARK_CONFIGS}', '{COST_CENTER}', '{WARNING_THRESHOLD_MINS}', '{LOB}', 
    '{WARNING_DL_GROUP}', '{min_version}', '{max_version}', '{IS_ACTIVE}', 
    '{INSERTED_BY}', '{UPDATED_BY}', '{datetime.datetime.now()}', '{datetime.datetime.now()}'
);
"""

# Insert statement for the layer-specific detail table (Corrected to match schema)
if ETL_LAYER == 'L0':
    detail_query = f"""
    INSERT INTO data_flow_l0_detail (
        id, DATA_FLOW_GROUP_ID, SOURCE, SOURCE_OBJ_SCHEMA, SOURCE_OBJ_NAME, LOB, 
        LOAD_TYPE, INPUT_FILE_FORMAT, STORAGE_TYPE, DQ_LOGIC, DELIMETER, 
        CUSTOM_SCHEMA, CDC_LOGIC, TRANSFORM_QUERY, PRESTAG_FLAG, PARTITION, 
        LS_FLAG, LS_DETAIL
    )
    VALUES (
        '{entry_id}', '{DATA_FLOW_GROUP_ID}', '{SOURCE}', '{SOURCE_OBJ_SCHEMA}', 
        '{SOURCE_OBJ_NAME}', '{LOB}', '{L0_LOAD_TYPE}', '{INPUT_FILE_FORMAT}', 
        '{STORAGE_TYPE}', '{DQ_LOGIC}', '{DELIMETER}', '{CUSTOM_SCHEMA}', 
        '{CDC_LOGIC}', '{L0_TRANSFORM_QUERY}', '{PRESTAG_FLAG}', '{PARTITION}', 
        '{LS_FLAG}', '{LS_DETAIL}'
    );
    """
elif ETL_LAYER in ['L1', 'L2']:
    detail_query = f"""
    INSERT INTO data_flow_pb_detail (
        id, DATA_FLOW_GROUP_ID, LOB, TARGET_OBJ_SCHEMA, TARGET_OBJ_NAME, PRIORITY, 
        TARGET_OBJ_TYPE, TRANSFORM_QUERY, GENERIC_SCRIPTS, SOURCE_PK, TARGET_PK, 
        LOAD_TYPE, PARTITION_METHOD, PARTITION_OR_INDEX, CUSTOM_SCRIPT_PARAMS, 
        RETENTION_DETAILS
    )
    VALUES (
        '{entry_id}', '{DATA_FLOW_GROUP_ID}', '{LOB}', '{TARGET_OBJ_SCHEMA}', 
        '{TARGET_OBJ_NAME}', '{PRIORITY}', '{TARGET_OBJ_TYPE}', '{PB_TRANSFORM_QUERY}', 
        '{GENERIC_SCRIPTS}', '{SOURCE_PK}', '{TARGET_PK}', '{PB_LOAD_TYPE}', 
        '{PARTITION_METHOD}', '{PARTITION_OR_INDEX}', '{CUSTOM_SCRIPT_PARAMS}', 
        '{RETENTION_DETAILS}'
    );
    """

# --- Database Interaction ---
if __name__ == '__main__':
    conn = None
    try:
        conn = sqlite3.connect('pipelines.db')
        cursor = conn.cursor()

        print("--- Generated SQL Queries ---")
        print("Header Query:")
        print(header_query)
        print("\nDetail Query:")
        print(detail_query)
        print("------------------------------")
        
        # Execute the hardcoded queries
        print(f"Executing header query for ID: {entry_id}")
        cursor.execute(header_query)
        
        print(f"Executing detail query for layer: {ETL_LAYER}")
        cursor.execute(detail_query)

        # Commit the transaction to save changes
        conn.commit()
        print("\nData successfully saved to database! ✅")
        
    except sqlite3.Error as e:
        print(f"\nDatabase error occurred: {e}")
        if conn:
            conn.rollback() # Rollback any changes if an error occurs
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
    finally:
        if conn:
            conn.close()
            print("Database connection closed.")