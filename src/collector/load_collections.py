import os
import json
from pathlib import Path
from common.logger import log_info, log_error
from common.database import get_db_connection

def load_search_collections():
    log_info("=== collections 테이블 overwrite 시작 ===")

    # 환경변수 기반 config 경로 결정
    config_dir = os.getenv("AI4REF_CONFIG_DIR", "config")
    json_path = Path(config_dir) / "search_collections.json"

    if not json_path.exists():
        log_error(f"파일이 존재하지 않습니다: {json_path}")
        return False

    try:
        # JSON 읽기
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        collections = data.get("search_collections", [])
        if not collections:
            log_error("search_collections.json에 데이터가 없습니다.")
            return False

        conn = get_db_connection()
        cur = conn.cursor()

        # FK 종속 테이블 먼저 비우기
        cur.execute("DELETE FROM paper_collection")
        cur.execute("DELETE FROM collection_pmid")
        cur.execute("DELETE FROM unique_pmid")
        cur.execute("DELETE FROM filtered_pmid")
        cur.execute("DELETE FROM collections")

        # 새 데이터 삽입
        for c in collections:
            cur.execute("""
                INSERT INTO collections (name, search_term, retmax, enabled, description, created_at, updated_at)
                VALUES (%s, %s, %s, %s, %s, NOW(), NOW())
            """, (
                c.get("collection"),
                c.get("term"),
                c.get("retmax", 10000),
                c.get("enabled", True),
                c.get("description", "")
            ))

        conn.commit()
        cur.close()
        conn.close()

        log_info(f"overwrite 완료: {len(collections)}개 컬렉션 저장")
        return True

    except Exception as e:
        log_error(f"collections overwrite 실패: {e}")
        if 'conn' in locals():
            conn.rollback()
        return False

if __name__ == "__main__":
    load_search_collections()
