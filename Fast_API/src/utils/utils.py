import json
from fastapi_mail import ConnectionConfig, FastMail, MessageSchema, MessageType, NameEmail


file_path = "src/data/products.json"

def get_all_products():
    with open(file_path, 'r') as f:
        return json.load(f)


def create_products(products):
    with open(file_path, 'w') as f:
        json.dump(products, f)


email_conf = ConnectionConfig(
    MAIL_USERNAME="playsk862005@gmail.com",
    MAIL_PASSWORD="bafc kedg kwko dkxg",
    MAIL_FROM="playsk862005@gmail.com",
    MAIL_PORT=465,
    MAIL_SERVER="smtp.gmail.com",
    MAIL_FROM_NAME="FastAPI Demo Mail",
    MAIL_STARTTLS=False,
    MAIL_SSL_TLS=True,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True,
)


async def simple_send(email: str):
    body1 = """<p>Hi this test mail,<br>thanks for using Fastapi-mail<br>Your Order has been placed successfully.<br>by Master_SK</p> """

    message = MessageSchema(
            subject="Fastapi-Mail Test Order Confirmation",
            recipients=[email],
            body=body1,
            subtype=MessageType.html
        )

    fm = FastMail(email_conf)
    await fm.send_message(message)
    print("Mail has been sent successfully to ")