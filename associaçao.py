def cadastro_console():
    print("--- Formulário de Cadastro ---")
    nome = input("Digite seu nome: ")
    email = input("Digite seu e-mail: ")

    # Aqui você pode processar os dados (ex: salvar em um arquivo ou banco de dados)
    print("\nDados cadastrados:")
    print(f"Nome: {nome}")
    print(f"E-mail: {email}")

if __name__ == "__main__":
    cadastro_console()

import tkinter as tk
from tkinter import messagebox

def cadastrar_usuario():
    """
    Função chamada quando o botão 'Cadastrar' é clicado.
    """
    # 1. Obter os dados de TODOS os campos de entrada
    nome = entry_nome.get()
    email = entry_email.get()
    idade = entry_idade.get()     # Novo campo
    endereco = entry_endereco.get() # Novo campo

    # 2. Verificar se os campos não estão vazios
    # Ajustei a condição para verificar todos os 4 campos
    if nome and email and idade and endereco:
        # 3. Simular o processamento/salvamento dos dados
        print(f"Dados a serem salvos: Nome={nome}, Email={email}, Idade={idade}, Endereco={endereco}")

        # 4. Exibir a mensagem de sucesso usando uma caixa de diálogo (pop-up)
        messagebox.showinfo("Sucesso", "Cadastro efetuado com sucesso!")

        # Opcional: Limpar os campos após o cadastro
        entry_nome.delete(0, tk.END)
        entry_email.delete(0, tk.END)
        entry_idade.delete(0, tk.END)
        entry_endereco.delete(0, tk.END)
    else:
        # Exibir um aviso se algum campo estiver vazio
        messagebox.showwarning("Aviso", "Por favor, preencha todos os campos.")

# --- Configuração da Interface Gráfica ---

# 1. Cria a janela principal da aplicação
root = tk.Tk()
root.title("Formulário de Cadastro Completo")
# Ajustei o tamanho da janela para acomodar mais campos
root.geometry("350x300")

# 2. Adiciona os Widgets (Rótulos e Campos de Entrada)

# Campo Nome
tk.Label(root, text="Nome:").pack(pady=2)
entry_nome = tk.Entry(root, width=30)
entry_nome.pack(pady=2)

# Campo E-mail
tk.Label(root, text="E-mail:").pack(pady=2)
entry_email = tk.Entry(root, width=30)
entry_email.pack(pady=2)

# Campo Idade (NOVO)
tk.Label(root, text="Idade:").pack(pady=2)
entry_idade = tk.Entry(root, width=30)
entry_idade.pack(pady=2)

# Campo Endereço (NOVO)
tk.Label(root, text="Endereço:").pack(pady=2)
entry_endereco = tk.Entry(root, width=30)
entry_endereco.pack(pady=2)

# 3. Cria o Botão "Cadastrar"
button_cadastrar = tk.Button(root, text="Cadastrar", command=cadastrar_usuario)
button_cadastrar.pack(pady=15) # Adiciona o botão com espaçamento maior

# 4. Inicia o loop principal da aplicação para manter a janela aberta
root.mainloop()

