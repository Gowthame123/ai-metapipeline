# # import streamlit as st
# # import sqlite3
# # import datetime

# # def init_db():
# #     """
# #     Initializes the SQLite database and creates the necessary tables.
# #     """
# #     conn = sqlite3.connect('pipelines.db')
# #     cursor = conn.cursor()

# #     # Table 1: data_flow_control_header (Corrected Schema)
# #     cursor.execute("""
# #         CREATE TABLE IF NOT EXISTS data_flow_control_header (
# #             id TEXT PRIMARY KEY,
# #             DATA_FLOW_GROUP_ID STRING,
# #             BUSINESS_UNIT STRING,
# #             PRODUCT_OWNER STRING,
# #             TRIGGER_TYPE STRING,
# #             BUSINESS_OBJECT_NAME STRING,
# #             ETL_LAYER STRING,
# #             COMPUTE_CLASS STRING,
# #             COMPUTE_CLASS_DEV STRING,
# #             DATA_SME STRING,
# #             INGESTION_MODE STRING,
# #             INGESTION_BUCKET STRING,
# #             SPARK_CONFIGS STRING,
# #             COST_CENTER STRING,
# #             WARNING_THRESHOLD_MINS INT,
# #             LOB STRING,
# #             WARNING_DL_GROUP STRING,
# #             min_version DECIMAL(10,2),
# #             max_version DECIMAL(10,2),
# #             IS_ACTIVE STRING,
# #             INSERTED_BY STRING,
# #             UPDATED_BY STRING,
# #             INSERTED_TS STRING,
# #             UPDATED_TS STRING
# #         )
# #     """)
    
# #     # Table 2: data_flow_l0_detail (L0 Specifics - Updated Schema)
# #     cursor.execute("""
# #         CREATE TABLE IF NOT EXISTS data_flow_l0_detail (
# #             id TEXT PRIMARY KEY,
# #             DATA_FLOW_GROUP_ID STRING,
# #             SOURCE STRING,
# #             SOURCE_OBJ_SCHEMA STRING,
# #             SOURCE_OBJ_NAME STRING,
# #             INPUT_FILE_FORMAT STRING,
# #             STORAGE_TYPE STRING,
# #             CUSTOM_SCHEMA STRING,
# #             DELIMETER STRING,
# #             DQ_LOGIC STRING,
# #             CDC_LOGIC STRING,
# #             TRANSFORM_QUERY STRING,
# #             LOAD_TYPE STRING,
# #             PRESTAG_FLAG STRING,
# #             PARTITION STRING,
# #             LS_FLAG STRING,
# #             LS_DETAIL STRING,
# #             LOB STRING
# #         )
# #     """)
    
# #     # Table 3: data_flow_pb_detail (L1/L2 Specifics - Updated Schema)
# #     cursor.execute("""
# #         CREATE TABLE IF NOT EXISTS data_flow_pb_detail (
# #             id TEXT PRIMARY KEY,
# #             DATA_FLOW_GROUP_ID STRING,
# #             TARGET_OBJ_SCHEMA STRING,
# #             TARGET_OBJ_NAME STRING,
# #             PRIORITY STRING,
# #             TARGET_OBJ_TYPE STRING,
# #             TRANSFORM_QUERY STRING,
# #             GENERIC_SCRIPTS STRING,
# #             SOURCE_PK STRING,
# #             TARGET_PK STRING,
# #             LOAD_TYPE STRING,
# #             PARTITION_METHOD STRING,
# #             PARTITION_OR_INDEX STRING,
# #             CUSTOM_SCRIPT_PARAMS STRING,
# #             RETENTION_DETAILS STRING,
# #             LOB STRING
# #         )
# #     """)

# #     conn.commit()
# #     conn.close()

# # def save_pipeline_data(pipeline_data):
# #     """Inserts or updates pipeline data across the three tables."""
# #     conn = sqlite3.connect('pipelines.db')
# #     cursor = conn.cursor()
    
# #     pipeline_id = pipeline_data.get('id')
# #     current_layer = pipeline_data.get('layer')
    
# #     # --- Step 1: Save to data_flow_control_header (common to all layers) ---
# #     header_data = {
# #         'id': pipeline_id,
# #         'DATA_FLOW_GROUP_ID': pipeline_data.get('DATA_FLOW_GROUP_ID'),
# #         'BUSINESS_UNIT': pipeline_data.get('BUSINESS_UNIT'),
# #         'PRODUCT_OWNER': pipeline_data.get('PRODUCT_OWNER'),
# #         'TRIGGER_TYPE': pipeline_data.get('TRIGGER_TYPE'),
# #         'BUSINESS_OBJECT_NAME': pipeline_data.get('BUSINESS_OBJECT_NAME'),
# #         'ETL_LAYER': pipeline_data.get('ETL_LAYER'),
# #         'COMPUTE_CLASS': pipeline_data.get('COMPUTE_CLASS'),
# #         'COMPUTE_CLASS_DEV': pipeline_data.get('COMPUTE_CLASS_DEV'),
# #         'DATA_SME': pipeline_data.get('DATA_SME'),
# #         'INGESTION_MODE': pipeline_data.get('INGESTION_MODE'),
# #         'INGESTION_BUCKET': pipeline_data.get('INGESTION_BUCKET'),
# #         'SPARK_CONFIGS': pipeline_data.get('SPARK_CONFIGS'),
# #         'COST_CENTER': pipeline_data.get('COST_CENTER'),
# #         'WARNING_THRESHOLD_MINS': int(pipeline_data.get('WARNING_THRESHOLD_MINS', 0)), # Cast to INT
# #         'LOB': pipeline_data.get('LOB'),
# #         'WARNING_DL_GROUP': pipeline_data.get('WARNING_DL_GROUP'),
# #         'min_version': float(pipeline_data.get('min_version', 0.0)), # Cast to DECIMAL
# #         'max_version': float(pipeline_data.get('max_version', 0.0)), # Cast to DECIMAL
# #         'IS_ACTIVE': pipeline_data.get('IS_ACTIVE'),
# #         'INSERTED_BY': pipeline_data.get('INSERTED_BY'),
# #         'UPDATED_BY': pipeline_data.get('UPDATED_BY'),
# #         'INSERTED_TS': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
# #         'UPDATED_TS': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
# #     }
    
# #     columns = ', '.join(header_data.keys())
# #     placeholders = ', '.join('?' * len(header_data))
# #     values = tuple(header_data.values())
    
# #     cursor.execute(f"SELECT COUNT(*) FROM data_flow_control_header WHERE id = ?", (pipeline_id,))
# #     exists = cursor.fetchone()[0]
    
# #     if exists > 0:
# #         update_cols = ', '.join([f'{col} = ?' for col in header_data.keys()])
# #         cursor.execute(f"UPDATE data_flow_control_header SET {update_cols} WHERE id = ?", values + (pipeline_id,))
# #     else:
# #         cursor.execute(f"INSERT INTO data_flow_control_header ({columns}) VALUES ({placeholders})", values)
        
# #     # --- Step 2: Save to layer-specific detail table ---
# #     if current_layer == "L0":
# #         l0_data = {
# #             'id': pipeline_id,
# #             'DATA_FLOW_GROUP_ID': pipeline_data.get('DATA_FLOW_GROUP_ID'),
# #             'SOURCE': pipeline_data.get('SOURCE'),
# #             'SOURCE_OBJ_SCHEMA': pipeline_data.get('SOURCE_OBJ_SCHEMA'),
# #             'SOURCE_OBJ_NAME': pipeline_data.get('SOURCE_OBJ_NAME'),
# #             'INPUT_FILE_FORMAT': pipeline_data.get('INPUT_FILE_FORMAT'),
# #             'STORAGE_TYPE': pipeline_data.get('STORAGE_TYPE'),
# #             'CUSTOM_SCHEMA': pipeline_data.get('CUSTOM_SCHEMA'),
# #             'DELIMETER': pipeline_data.get('DELIMETER'),
# #             'DQ_LOGIC': pipeline_data.get('DQ_LOGIC'),
# #             'CDC_LOGIC': pipeline_data.get('CDC_LOGIC'),
# #             'TRANSFORM_QUERY': pipeline_data.get('TRANSFORM_QUERY'),
# #             'LOAD_TYPE': pipeline_data.get('LOAD_TYPE'),
# #             'PRESTAG_FLAG': pipeline_data.get('PRESTAG_FLAG'),
# #             'PARTITION': pipeline_data.get('PARTITION'),
# #             'LS_FLAG': pipeline_data.get('LS_FLAG'),
# #             'LS_DETAIL': pipeline_data.get('LS_DETAIL'),
# #             'LOB': pipeline_data.get('LOB')
# #         }
        
# #         columns = ', '.join(l0_data.keys())
# #         placeholders = ', '.join('?' * len(l0_data))
# #         values = tuple(l0_data.values())

# #         cursor.execute(f"SELECT COUNT(*) FROM data_flow_l0_detail WHERE id = ?", (pipeline_id,))
# #         exists = cursor.fetchone()[0]

# #         if exists > 0:
# #             update_cols = ', '.join([f'{col} = ?' for col in l0_data.keys()])
# #             cursor.execute(f"UPDATE data_flow_l0_detail SET {update_cols} WHERE id = ?", values + (pipeline_id,))
# #         else:
# #             cursor.execute(f"INSERT INTO data_flow_l0_detail ({columns}) VALUES ({placeholders})", values)

# #     elif current_layer in ["L1", "L2"]:
# #         pb_data = {
# #             'id': pipeline_id,
# #             'DATA_FLOW_GROUP_ID': pipeline_data.get('DATA_FLOW_GROUP_ID'),
# #             'TARGET_OBJ_SCHEMA': pipeline_data.get('TARGET_OBJ_SCHEMA'),
# #             'TARGET_OBJ_NAME': pipeline_data.get('TARGET_OBJ_NAME'),
# #             'PRIORITY': pipeline_data.get('PRIORITY'),
# #             'TARGET_OBJ_TYPE': pipeline_data.get('TARGET_OBJ_TYPE'),
# #             'TRANSFORM_QUERY': pipeline_data.get('TRANSFORM_QUERY'),
# #             'GENERIC_SCRIPTS': pipeline_data.get('GENERIC_SCRIPTS'),
# #             'SOURCE_PK': pipeline_data.get('SOURCE_PK'),
# #             'TARGET_PK': pipeline_data.get('TARGET_PK'),
# #             'LOAD_TYPE': pipeline_data.get('LOAD_TYPE'),
# #             'PARTITION_METHOD': pipeline_data.get('PARTITION_METHOD'),
# #             'PARTITION_OR_INDEX': pipeline_data.get('PARTITION_OR_INDEX'),
# #             'CUSTOM_SCRIPT_PARAMS': pipeline_data.get('CUSTOM_SCRIPT_PARAMS'),
# #             'RETENTION_DETAILS': pipeline_data.get('RETENTION_DETAILS'),
# #             'LOB': pipeline_data.get('LOB')
# #         }
        
# #         columns = ', '.join(pb_data.keys())
# #         placeholders = ', '.join('?' * len(pb_data))
# #         values = tuple(pb_data.values())

# #         cursor.execute(f"SELECT COUNT(*) FROM data_flow_pb_detail WHERE id = ?", (pipeline_id,))
# #         exists = cursor.fetchone()[0]
        
# #         if exists > 0:
# #             update_cols = ', '.join([f'{col} = ?' for col in pb_data.keys()])
# #             cursor.execute(f"UPDATE data_flow_pb_detail SET {update_cols} WHERE id = ?", values + (pipeline_id,))
# #         else:
# #             cursor.execute(f"INSERT INTO data_flow_pb_detail ({columns}) VALUES ({placeholders})", values)
    
# #     conn.commit()
# #     conn.close()
# #     st.success("Pipeline data saved to database! ✅")

# # def get_all_pipelines():
# #     """Fetches all pipelines from the database by joining tables."""
# #     conn = sqlite3.connect('pipelines.db')
# #     cursor = conn.cursor()

# #     # Join the header table with L0 and L1/L2 tables to get all data
# #     cursor.execute("""
# #         SELECT
# #             h.id, h.DATA_FLOW_GROUP_ID, h.BUSINESS_UNIT, h.PRODUCT_OWNER, h.LOB, h.INSERTED_TS, h.UPDATED_TS, h.ETL_LAYER, h.TRIGGER_TYPE, h.BUSINESS_OBJECT_NAME, h.COMPUTE_CLASS, h.COMPUTE_CLASS_DEV, h.DATA_SME, h.INGESTION_BUCKET, h.SPARK_CONFIGS, h.COST_CENTER, h.WARNING_THRESHOLD_MINS, h.WARNING_DL_GROUP, h.min_version, h.max_version, h.INGESTION_MODE, h.INSERTED_BY, h.UPDATED_BY,
# #             l0.SOURCE, l0.SOURCE_OBJ_SCHEMA, l0.SOURCE_OBJ_NAME, l0.INPUT_FILE_FORMAT, l0.STORAGE_TYPE, l0.CUSTOM_SCHEMA, l0.DELIMETER, l0.DQ_LOGIC, l0.CDC_LOGIC, l0.TRANSFORM_QUERY as L0_TRANSFORM_QUERY, l0.LOAD_TYPE, l0.PRESTAG_FLAG, l0.PARTITION as L0_PARTITION, l0.LS_FLAG as L0_LS_FLAG, l0.LS_DETAIL as L0_LS_DETAIL,
# #             pb.TARGET_OBJ_SCHEMA, pb.TARGET_OBJ_NAME, pb.PRIORITY, pb.TARGET_OBJ_TYPE, pb.TRANSFORM_QUERY as PB_TRANSFORM_QUERY, pb.GENERIC_SCRIPTS, pb.SOURCE_PK, pb.TARGET_PK, pb.LOAD_TYPE as PB_LOAD_TYPE, pb.PARTITION_METHOD, pb.PARTITION_OR_INDEX, pb.CUSTOM_SCRIPT_PARAMS as PB_CUSTOM_SCRIPT_PARAMS, pb.RETENTION_DETAILS
# #         FROM data_flow_control_header h
# #         LEFT JOIN data_flow_l0_detail l0 ON h.id = l0.id
# #         LEFT JOIN data_flow_pb_detail pb ON h.id = pb.id
# #     """)

# #     columns = [col[0] for col in cursor.description]
# #     pipelines = [dict(zip(columns, row)) for row in cursor.fetchall()]
# #     conn.close()
# #     return pipelines

# # def get_pipeline_by_id(pipeline_id):
# #     """Fetches a single pipeline from the database by ID."""
# #     conn = sqlite3.connect('pipelines.db')
# #     cursor = conn.cursor()

# #     cursor.execute("""
# #         SELECT
# #             h.id, h.DATA_FLOW_GROUP_ID, h.BUSINESS_UNIT, h.PRODUCT_OWNER, h.LOB, h.INSERTED_TS, h.UPDATED_TS, h.ETL_LAYER, h.TRIGGER_TYPE, h.BUSINESS_OBJECT_NAME, h.COMPUTE_CLASS, h.COMPUTE_CLASS_DEV, h.DATA_SME, h.INGESTION_BUCKET, h.SPARK_CONFIGS, h.COST_CENTER, h.WARNING_THRESHOLD_MINS, h.WARNING_DL_GROUP, h.min_version, h.max_version, h.INGESTION_MODE, h.INSERTED_BY, h.UPDATED_BY,
# #             l0.SOURCE, l0.SOURCE_OBJ_SCHEMA, l0.SOURCE_OBJ_NAME, l0.INPUT_FILE_FORMAT, l0.STORAGE_TYPE, l0.CUSTOM_SCHEMA, l0.DELIMETER, l0.DQ_LOGIC, l0.CDC_LOGIC, l0.TRANSFORM_QUERY as L0_TRANSFORM_QUERY, l0.LOAD_TYPE, l0.PRESTAG_FLAG, l0.PARTITION as L0_PARTITION, l0.LS_FLAG as L0_LS_FLAG, l0.LS_DETAIL as L0_LS_DETAIL,
# #             pb.TARGET_OBJ_SCHEMA, pb.TARGET_OBJ_NAME, pb.PRIORITY, pb.TARGET_OBJ_TYPE, pb.TRANSFORM_QUERY as PB_TRANSFORM_QUERY, pb.GENERIC_SCRIPTS, pb.SOURCE_PK, pb.TARGET_PK, pb.LOAD_TYPE as PB_LOAD_TYPE, pb.PARTITION_METHOD, pb.PARTITION_OR_INDEX, pb.CUSTOM_SCRIPT_PARAMS as PB_CUSTOM_SCRIPT_PARAMS, pb.RETENTION_DETAILS
# #         FROM data_flow_control_header h
# #         LEFT JOIN data_flow_l0_detail l0 ON h.id = l0.id
# #         LEFT JOIN data_flow_pb_detail pb ON h.id = pb.id
# #         WHERE h.id = ?
# #     """, (pipeline_id,))

# #     columns = [col[0] for col in cursor.description]
# #     pipeline_data = cursor.fetchone()
# #     conn.close()
# #     if pipeline_data:
# #         return dict(zip(columns, pipeline_data))
# #     return None

import streamlit as st
import sqlite3
import datetime

def init_db():
    """
    Initializes the SQLite database and creates the necessary tables.
    """
    conn = sqlite3.connect('pipelines.db')
    cursor = conn.cursor()

    # Table 1: data_flow_control_header (LOB removed)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS data_flow_control_header (
            id TEXT PRIMARY KEY,
            DATA_FLOW_GROUP_ID STRING,
            BUSINESS_UNIT STRING,
            PRODUCT_OWNER STRING,
            TRIGGER_TYPE STRING,
            BUSINESS_OBJECT_NAME STRING,
            ETL_LAYER STRING,
            COMPUTE_CLASS STRING,
            COMPUTE_CLASS_DEV STRING,
            DATA_SME STRING,
            INGESTION_MODE STRING,
            INGESTION_BUCKET STRING,
            SPARK_CONFIGS STRING,
            COST_CENTER STRING,
            WARNING_THRESHOLD_MINS INT,
            WARNING_DL_GROUP STRING,
            min_version DECIMAL(10,2),
            max_version DECIMAL(10,2),
            IS_ACTIVE STRING,
            INSERTED_BY STRING,
            UPDATED_BY STRING,
            INSERTED_TS STRING,
            UPDATED_TS STRING
        )
    """)
    
    # Table 2: data_flow_l0_detail (LOB added)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS data_flow_l0_detail (
            id TEXT PRIMARY KEY,
            DATA_FLOW_GROUP_ID STRING,
            SOURCE STRING,
            SOURCE_OBJ_SCHEMA STRING,
            SOURCE_OBJ_NAME STRING,
            INPUT_FILE_FORMAT STRING,
            STORAGE_TYPE STRING,
            CUSTOM_SCHEMA STRING,
            DELIMETER STRING,
            DQ_LOGIC STRING,
            CDC_LOGIC STRING,
            TRANSFORM_QUERY STRING,
            LOAD_TYPE STRING,
            PRESTAG_FLAG STRING,
            PARTITION STRING,
            LS_FLAG STRING,
            LS_DETAIL STRING,
            LOB STRING
        )
    """)
    
    # Table 3: data_flow_pb_detail (LOB added)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS data_flow_pb_detail (
            id TEXT PRIMARY KEY,
            DATA_FLOW_GROUP_ID STRING,
            TARGET_OBJ_SCHEMA STRING,
            TARGET_OBJ_NAME STRING,
            PRIORITY STRING,
            TARGET_OBJ_TYPE STRING,
            TRANSFORM_QUERY STRING,
            GENERIC_SCRIPTS STRING,
            SOURCE_PK STRING,
            TARGET_PK STRING,
            LOAD_TYPE STRING,
            PARTITION_METHOD STRING,
            PARTITION_OR_INDEX STRING,
            CUSTOM_SCRIPT_PARAMS STRING,
            RETENTION_DETAILS STRING,
            LOB STRING
        )
    """)

    conn.commit()
    conn.close()

def save_pipeline_data(pipeline_data):
    """Inserts or updates pipeline data across the three tables."""
    conn = sqlite3.connect('pipelines.db')
    cursor = conn.cursor()
    
    pipeline_id = pipeline_data.get('id')
    current_layer = pipeline_data.get('layer')
    
    # --- Step 1: Save to data_flow_control_header (common to all layers) ---
    header_data = {
        'id': pipeline_id,
        'DATA_FLOW_GROUP_ID': pipeline_data.get('DATA_FLOW_GROUP_ID'),
        'BUSINESS_UNIT': pipeline_data.get('BUSINESS_UNIT'),
        'PRODUCT_OWNER': pipeline_data.get('PRODUCT_OWNER'),
        'TRIGGER_TYPE': pipeline_data.get('TRIGGER_TYPE'),
        'BUSINESS_OBJECT_NAME': pipeline_data.get('BUSINESS_OBJECT_NAME'),
        'ETL_LAYER': pipeline_data.get('ETL_LAYER'),
        'COMPUTE_CLASS': pipeline_data.get('COMPUTE_CLASS'),
        'COMPUTE_CLASS_DEV': pipeline_data.get('COMPUTE_CLASS_DEV'),
        'DATA_SME': pipeline_data.get('DATA_SME'),
        'INGESTION_MODE': pipeline_data.get('INGESTION_MODE'),
        'INGESTION_BUCKET': pipeline_data.get('INGESTION_BUCKET'),
        'SPARK_CONFIGS': pipeline_data.get('SPARK_CONFIGS'),
        'COST_CENTER': pipeline_data.get('COST_CENTER'),
        'WARNING_THRESHOLD_MINS': pipeline_data.get('WARNING_THRESHOLD_MINS'),
        'WARNING_DL_GROUP': pipeline_data.get('WARNING_DL_GROUP'),
        'min_version': pipeline_data.get('min_version'),
        'max_version': pipeline_data.get('max_version'),
        'IS_ACTIVE': pipeline_data.get('IS_ACTIVE'),
        'INSERTED_BY': pipeline_data.get('INSERTED_BY'),
        'UPDATED_BY': pipeline_data.get('UPDATED_BY'),
        'INSERTED_TS': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'UPDATED_TS': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    columns = ', '.join(header_data.keys())
    placeholders = ', '.join('?' * len(header_data))
    values = tuple(header_data.values())
    
    cursor.execute(f"SELECT COUNT(*) FROM data_flow_control_header WHERE id = ?", (pipeline_id,))
    exists = cursor.fetchone()[0]
    
    if exists > 0:
        update_cols = ', '.join([f'{col} = ?' for col in header_data.keys()])
        cursor.execute(f"UPDATE data_flow_control_header SET {update_cols} WHERE id = ?", values + (pipeline_id,))
    else:
        cursor.execute(f"INSERT INTO data_flow_control_header ({columns}) VALUES ({placeholders})", values)
        
    # --- Step 2: Save to layer-specific detail table ---
    if current_layer == "L0":
        l0_data = {
            'id': pipeline_id,
            'DATA_FLOW_GROUP_ID': pipeline_data.get('DATA_FLOW_GROUP_ID'),
            'SOURCE': pipeline_data.get('SOURCE'),
            'SOURCE_OBJ_SCHEMA': pipeline_data.get('SOURCE_OBJ_SCHEMA'),
            'SOURCE_OBJ_NAME': pipeline_data.get('SOURCE_OBJ_NAME'),
            'INPUT_FILE_FORMAT': pipeline_data.get('INPUT_FILE_FORMAT'),
            'STORAGE_TYPE': pipeline_data.get('STORAGE_TYPE'),
            'CUSTOM_SCHEMA': pipeline_data.get('CUSTOM_SCHEMA'),
            'DELIMETER': pipeline_data.get('DELIMETER'),
            'DQ_LOGIC': pipeline_data.get('DQ_LOGIC'),
            'CDC_LOGIC': pipeline_data.get('CDC_LOGIC'),
            'TRANSFORM_QUERY': pipeline_data.get('TRANSFORM_QUERY'),
            'LOAD_TYPE': pipeline_data.get('LOAD_TYPE'),
            'PRESTAG_FLAG': pipeline_data.get('PRESTAG_FLAG'),
            'PARTITION': pipeline_data.get('PARTITION'),
            'LS_FLAG': pipeline_data.get('LS_FLAG'),
            'LS_DETAIL': pipeline_data.get('LS_DETAIL'),
            'LOB': pipeline_data.get('LOB')
        }
        
        columns = ', '.join(l0_data.keys())
        placeholders = ', '.join('?' * len(l0_data))
        values = tuple(l0_data.values())

        cursor.execute(f"SELECT COUNT(*) FROM data_flow_l0_detail WHERE id = ?", (pipeline_id,))
        exists = cursor.fetchone()[0]

        if exists > 0:
            update_cols = ', '.join([f'{col} = ?' for col in l0_data.keys()])
            cursor.execute(f"UPDATE data_flow_l0_detail SET {update_cols} WHERE id = ?", values + (pipeline_id,))
        else:
            cursor.execute(f"INSERT INTO data_flow_l0_detail ({columns}) VALUES ({placeholders})", values)

    elif current_layer in ["L1", "L2"]:
        pb_data = {
            'id': pipeline_id,
            'DATA_FLOW_GROUP_ID': pipeline_data.get('DATA_FLOW_GROUP_ID'),
            'TARGET_OBJ_SCHEMA': pipeline_data.get('TARGET_OBJ_SCHEMA'),
            'TARGET_OBJ_NAME': pipeline_data.get('TARGET_OBJ_NAME'),
            'PRIORITY': pipeline_data.get('PRIORITY'),
            'TARGET_OBJ_TYPE': pipeline_data.get('TARGET_OBJ_TYPE'),
            'TRANSFORM_QUERY': pipeline_data.get('TRANSFORM_QUERY'),
            'GENERIC_SCRIPTS': pipeline_data.get('GENERIC_SCRIPTS'),
            'SOURCE_PK': pipeline_data.get('SOURCE_PK'),
            'TARGET_PK': pipeline_data.get('TARGET_PK'),
            'LOAD_TYPE': pipeline_data.get('LOAD_TYPE'),
            'PARTITION_METHOD': pipeline_data.get('PARTITION_METHOD'),
            'PARTITION_OR_INDEX': pipeline_data.get('PARTITION_OR_INDEX'),
            'CUSTOM_SCRIPT_PARAMS': pipeline_data.get('CUSTOM_SCRIPT_PARAMS'),
            'RETENTION_DETAILS': pipeline_data.get('RETENTION_DETAILS'),
            'LOB': pipeline_data.get('LOB')
        }
        
        columns = ', '.join(pb_data.keys())
        placeholders = ', '.join('?' * len(pb_data))
        values = tuple(pb_data.values())

        cursor.execute(f"SELECT COUNT(*) FROM data_flow_pb_detail WHERE id = ?", (pipeline_id,))
        exists = cursor.fetchone()[0]
        
        if exists > 0:
            update_cols = ', '.join([f'{col} = ?' for col in pb_data.keys()])
            cursor.execute(f"UPDATE data_flow_pb_detail SET {update_cols} WHERE id = ?", values + (pipeline_id,))
        else:
            cursor.execute(f"INSERT INTO data_flow_pb_detail ({columns}) VALUES ({placeholders})", values)
    
    conn.commit()
    conn.close()
    st.success("Pipeline data saved to database! ✅")

def get_all_pipelines():
    """Fetches all pipelines from the database by joining tables."""
    conn = sqlite3.connect('pipelines.db')
    cursor = conn.cursor()

    # Join the header table with L0 and L1/L2 tables to get all data
    cursor.execute("""
        SELECT
            h.id, h.DATA_FLOW_GROUP_ID, h.BUSINESS_UNIT, h.PRODUCT_OWNER, h.INSERTED_TS, h.UPDATED_TS, h.ETL_LAYER, h.TRIGGER_TYPE, h.BUSINESS_OBJECT_NAME, h.COMPUTE_CLASS, h.COMPUTE_CLASS_DEV, h.DATA_SME, h.INGESTION_BUCKET, h.SPARK_CONFIGS, h.COST_CENTER, h.WARNING_THRESHOLD_MINS, h.WARNING_DL_GROUP, h.min_version, h.max_version, h.INGESTION_MODE, h.INSERTED_BY, h.UPDATED_BY,
            l0.SOURCE, l0.SOURCE_OBJ_SCHEMA, l0.SOURCE_OBJ_NAME, l0.INPUT_FILE_FORMAT, l0.STORAGE_TYPE, l0.CUSTOM_SCHEMA, l0.DELIMETER, l0.DQ_LOGIC, l0.CDC_LOGIC, l0.TRANSFORM_QUERY as L0_TRANSFORM_QUERY, l0.LOAD_TYPE as L0_LOAD_TYPE, l0.PRESTAG_FLAG, l0.PARTITION as L0_PARTITION, l0.LS_FLAG as L0_LS_FLAG, l0.LS_DETAIL as L0_LS_DETAIL, l0.LOB as L0_LOB,
            pb.TARGET_OBJ_SCHEMA, pb.TARGET_OBJ_NAME, pb.PRIORITY, pb.TARGET_OBJ_TYPE, pb.TRANSFORM_QUERY as PB_TRANSFORM_QUERY, pb.GENERIC_SCRIPTS, pb.SOURCE_PK, pb.TARGET_PK, pb.LOAD_TYPE as PB_LOAD_TYPE, pb.PARTITION_METHOD, pb.PARTITION_OR_INDEX, pb.CUSTOM_SCRIPT_PARAMS as PB_CUSTOM_SCRIPT_PARAMS, pb.RETENTION_DETAILS, pb.LOB as PB_LOB
        FROM data_flow_control_header h
        LEFT JOIN data_flow_l0_detail l0 ON h.id = l0.id
        LEFT JOIN data_flow_pb_detail pb ON h.id = pb.id
    """)

    columns = [col[0] for col in cursor.description]
    pipelines = [dict(zip(columns, row)) for row in cursor.fetchall()]
    conn.close()
    return pipelines

def get_pipeline_by_id(pipeline_id):
    """Fetches a single pipeline from the database by ID."""
    conn = sqlite3.connect('pipelines.db')
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            h.id, h.DATA_FLOW_GROUP_ID, h.BUSINESS_UNIT, h.PRODUCT_OWNER, h.INSERTED_TS, h.UPDATED_TS, h.ETL_LAYER, h.TRIGGER_TYPE, h.BUSINESS_OBJECT_NAME, h.COMPUTE_CLASS, h.COMPUTE_CLASS_DEV, h.DATA_SME, h.INGESTION_BUCKET, h.SPARK_CONFIGS, h.COST_CENTER, h.WARNING_THRESHOLD_MINS, h.WARNING_DL_GROUP, h.min_version, h.max_version, h.INGESTION_MODE, h.INSERTED_BY, h.UPDATED_BY,
            l0.SOURCE, l0.SOURCE_OBJ_SCHEMA, l0.SOURCE_OBJ_NAME, l0.INPUT_FILE_FORMAT, l0.STORAGE_TYPE, l0.CUSTOM_SCHEMA, l0.DELIMETER, l0.DQ_LOGIC, l0.CDC_LOGIC, l0.TRANSFORM_QUERY as L0_TRANSFORM_QUERY, l0.LOAD_TYPE, l0.PRESTAG_FLAG, l0.PARTITION as L0_PARTITION, l0.LS_FLAG as L0_LS_FLAG, l0.LS_DETAIL as L0_LS_DETAIL, l0.LOB as L0_LOB,
            pb.TARGET_OBJ_SCHEMA, pb.TARGET_OBJ_NAME, pb.PRIORITY, pb.TARGET_OBJ_TYPE, pb.TRANSFORM_QUERY as PB_TRANSFORM_QUERY, pb.GENERIC_SCRIPTS, pb.SOURCE_PK, pb.TARGET_PK, pb.LOAD_TYPE as PB_LOAD_TYPE, pb.PARTITION_METHOD, pb.PARTITION_OR_INDEX, pb.CUSTOM_SCRIPT_PARAMS as PB_CUSTOM_SCRIPT_PARAMS, pb.RETENTION_DETAILS, pb.LOB as PB_LOB
        FROM data_flow_control_header h
        LEFT JOIN data_flow_l0_detail l0 ON h.id = l0.id
        LEFT JOIN data_flow_pb_detail pb ON h.id = pb.id
        WHERE h.id = ?
    """, (pipeline_id,))

    columns = [col[0] for col in cursor.description]
    pipeline_data = cursor.fetchone()
    conn.close()
    if pipeline_data:
        return dict(zip(columns, pipeline_data))
    return None


