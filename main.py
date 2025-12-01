import pandas as pd
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

CHAT_FILE = Path("data/_chat.txt")

def parse_date(timestamp_string: str) -> str:
    return timestamp_string.split(",")[0].strip("[").strip()


def parse_message_line(line: str) -> tuple[str, str, str] | None:
    if not line.startswith("[") or "possible-shelter" in line:
        return None
    
    try:
        ts, rest = line.split("] ", 1)
        sender, msg = rest.split(": ", 1)
        return ts, sender, msg
    except ValueError:
        return None


def parse_expense(ts: str, msg: str) -> dict | None:
    parts = msg.strip().split(" ")
    if len(parts) < 2:
        return None
    
    try:
        price = float(parts[0].strip(".").replace(",", "."))
        product = " ".join(parts[1:-1]) if len(parts) > 2 else parts[1]
        category = parts[-1] if len(parts) > 2 else "outros"
        
        return {
            "date": parse_date(ts),
            "price": price,
            "product": product,
            "category": category
        }
    except (ValueError, IndexError):
        return None


def load_expenses(chat_file: Path, sender_filter: str = "Ruan") -> list[dict]:
    expenses = []
    
    with open(chat_file, "r", encoding="utf-8") as file:
        for line in file:
            parsed = parse_message_line(line)
            if not parsed:
                continue
            
            ts, sender, msg = parsed
            if sender != sender_filter:
                continue
            
            expense = parse_expense(ts, msg)
            if expense:
                expense["sender"] = sender
                expenses.append(expense)
            else:
                logger.warning(f"Não foi possível processar: {line.strip()}")
    
    return expenses


def create_dataframe(expenses: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(expenses)
    if not df.empty:
        df["month"] = df["date"].apply(lambda x: int(x.split("/")[1]))
    return df


def analyze_expenses(df: pd.DataFrame):
    logger.info(f"Total de registros: {df.shape[0]}")
    logger.info(f"Categorias: {df.category.unique().tolist()}")
    
    monthly_totals = df.groupby("month")["price"].sum()
    
    print("\n--- Resumo Mensal ---")
    print(monthly_totals)
    
    print("\n--- Últimos registros ---")
    print(df.tail())


def export_to_excel(df: pd.DataFrame, output_path: str = "data/expenses.xlsx"):
    df.to_excel(output_path, index=False)
    logger.info(f"Exportado para: {output_path}")


def main():
    if not CHAT_FILE.exists():
        logger.error(f"Arquivo não encontrado: {CHAT_FILE}")
        return
    
    expenses = load_expenses(CHAT_FILE)
    df = create_dataframe(expenses)
    
    if df.empty:
        logger.warning("Nenhum gasto encontrado")
        return
    
    analyze_expenses(df)


if __name__ == "__main__":
    main()
