print('Hello from main')
print('Hello from repository')

def print_author():
    from dotenv import load_dotenv
    import os
    load_dotenv(dotenv_path=r'C:\Users\KakTyc\proj\git_urok\git1\.env')
    secret_key = os.getenv('AUTHOR')
    print(f'Автор проекта: {secret_key}')

print_author()
