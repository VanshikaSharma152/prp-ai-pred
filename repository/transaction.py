from config.dbconfig import db
import pandas as pd

class transaction:
    def __init__(self):
        self.db = db

    def get_all_transactions(self, user_id):
        try:
            query = """
                    FOR transaction IN transactions
                    FILTER transaction.user_id == @userId
                    COLLECT day = DATE_FORMAT(DATE_TIMESTAMP(transaction.date), "%y-%m-%d") INTO group
                    LET totalAmount = SUM(group[*].transaction.amount)
                    SORT day ASC
                    RETURN {
                        day: day,
                        totalAmount: totalAmount
                    }
                    """
            cursor = self.db.aql.execute(query, bind_vars={"userId": user_id})
            results = list(cursor)
            df = pd.DataFrame(results)
            df = df.rename(columns={'day': 'ds', 'totalAmount': 'y'})
            # df['ds'] = pd.to_datetime(df['ds'])
            print("✅ Transactions fetched successfully")
            return df  
        except Exception as e:
            print("❌ Error fetching transactions:", e)
            return []
        