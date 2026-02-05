import json
import os
import time


class GameRecords:
    """Класс для управления рекордами игры"""

    RECORDS_FILE = "game_records.json"

    @staticmethod
    def load_records():
        """Загружает рекорды из файла JSON"""
        if os.path.exists(GameRecords.RECORDS_FILE):
            try:
                with open(GameRecords.RECORDS_FILE, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return {"records": [], "best_score": 0, "best_percentage": 0}
        return {"records": [], "best_score": 0, "best_percentage": 0}

    @staticmethod
    def save_records(records_data):
        """Сохраняет рекорды в файл JSON"""
        with open(GameRecords.RECORDS_FILE, 'w', encoding='utf-8') as f:
            json.dump(records_data, f, ensure_ascii=False, indent=2)

    @staticmethod
    def add_record(player_name, score, percentage, level, time_taken):
        """Добавляет новый рекорд"""
        records_data = GameRecords.load_records()

        new_record = {
            "player_name": player_name,
            "score": score,
            "percentage": percentage,
            "level": level,
            "time_taken": time_taken,
            "date": time.strftime("%Y-%m-%d %H:%M:%S")
        }

        records_data["records"].append(new_record)
        records_data["records"].sort(key=lambda x: x["score"], reverse=True)
        records_data["records"] = records_data["records"][:10]
        if score > records_data["best_score"]:
            records_data["best_score"] = score

        if percentage > records_data["best_percentage"]:
            records_data["best_percentage"] = percentage

        GameRecords.save_records(records_data)
        return records_data