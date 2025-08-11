# common/database.py - 데이터베이스 연결 통합 관리
import psycopg2
import os
from pathlib import Path
from dotenv import load_dotenv
from common.logger import log_error, log_debug

# 프로젝트 루트 기준으로 .env 로드 (어느 디렉토리에서 실행해도 안정적으로 불러오기)
PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(dotenv_path=PROJECT_ROOT / ".env")

def get_db_connection():
    """
    표준 데이터베이스 연결을 반환합니다.
    환경변수(.env) 우선, 미설정 시 기본값 사용
    """
    try:
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST", "localhost"),
            database=os.getenv("DB_NAME", "ai4ref"),
            user=os.getenv("DB_USER", "postgres"),
            password=os.getenv("DB_PASSWORD", "postgres"),
            port=os.getenv("DB_PORT", "5432"),
            sslmode=os.getenv("DB_SSLMODE", "prefer")  # SSL 지원
        )
        log_debug(f"데이터베이스 연결 성공: {os.getenv('DB_HOST', 'localhost')}:{os.getenv('DB_PORT', '5432')}")
        return conn
    except psycopg2.Error as e:
        log_error(f"데이터베이스 연결 실패: {e}")
        raise

def execute_query(query: str, params=None, fetch_one=False, fetch_all=False):
    """
    단일 쿼리 실행 헬퍼 함수
    - fetch_one=True: 첫 행 반환
    - fetch_all=True: 전체 행 반환
    """
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        
        cur.execute(query, params)
        
        result = None
        if fetch_one:
            result = cur.fetchone()
        elif fetch_all:
            result = cur.fetchall()
        
        conn.commit()
        cur.close()
        conn.close()
        
        return result
        
    except psycopg2.Error as e:
        log_error(f"쿼리 실행 오류: {e}")
        if 'conn' in locals():
            conn.rollback()
        raise

def execute_many(query: str, data_list):
    """
    다중 레코드 배치 실행 헬퍼 함수
    - data_list: [(...), (...), ...]
    """
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        
        cur.executemany(query, data_list)
        
        conn.commit()
        affected_rows = cur.rowcount
        cur.close()
        conn.close()
        
        return affected_rows
        
    except psycopg2.Error as e:
        log_error(f"배치 실행 오류: {e}")
        if 'conn' in locals():
            conn.rollback()
        raise
