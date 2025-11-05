from Database import Database
from UserService import UserService
from models.User import User
import pandas as pd

db = Database("mysql+mysqlconnector://root:pwd@localhost/test")
user_service = UserService(db)

users: list[User] = user_service.get_all_users()

for u in users:
    print(u)


df = pd.read_parquet("convert_csv_to_parquet/files/users.parquet")

print(df.columns)

user_exists = ((df['id'] == 1) & (df['name'] == 'Alice') & (df['age'] == 25)).any()

result = df.query("id == 1 and name == 'Alice' and age == 25")

if not result.empty:
    print("user exist")
else:
    print("user doesnt exist")
