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
    # по одному обязательному символу из каждой группы
    password = [random.choice(pool) for pool in pools]
    # остальное заполняем из общего набора
    all_chars = "".join(pools)
    password += [random.choice(all_chars) for _ in range(length - 4)]
    random.shuffle(password)
    return "".join(password)


# Пример использования
print(generate_password())      # например: A4Fk-h9QDFE~
print(generate_password(16))    # например: eB%Z4>)c^YiF~Qhl