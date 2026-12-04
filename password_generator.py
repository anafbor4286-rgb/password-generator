import random
import string
def generate_password(length=12):
    """Сгенерировать случайный пароль.
    Пароль состоит из букв верхнего и нижнего регистра, цифр и символов.
    Гарантируется наличие минимум одной заглавной буквы, одной строчной,
    одной цифры и одного символа.
    Args:
        length: длина пароля, не меньше 4.
    Returns:
        строка с паролем.
    Raises:
        ValueError: если length меньше 4.
    """
    if length < 4:
        raise ValueError("length должен быть не меньше 4")
    pools = [
        string.ascii_uppercase,
        string.ascii_lowercase,
        string.digits,
        string.punctuation,
    ]
    password = [random.choice(pool) for pool in pools]
    all_chars = "".join(pools)
    password += [random.choice(all_chars) for _ in range(length - 4)]
    random.shuffle(password)
    return "".join(password)
print(generate_password())     
print(generate_password(16))    
