'''
13) Solicite o nome de usuário e a senha. Permita o acesso apenas quando o usuário 
for "admin" e a senha for "1234".

'''

login = input('Digite o usuário: ')
senha = int(input('Digite a senha: '))

if login == 'admin' and senha == 1234:
    print('Acesso Permitido!')
else:
    print('Acesso Negado!')