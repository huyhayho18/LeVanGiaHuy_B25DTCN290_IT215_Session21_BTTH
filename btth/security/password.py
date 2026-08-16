import bcrypt

def hash_pass(password: str):
    pass_byte=password.encode('utf-8')

    salt=bcrypt.gensalt()

    hash_pass= bcrypt.hashpw(
        pass_byte,salt
    )
    return hash_pass.decode('utf-8')


def verify_pass(plain_word:str, hash_pass: str):
    return bcrypt.checkpw(plain_word.encode('utf-8'),hash_pass.encode('utf-8'))

