from tkinter import *
from tkinter import ttk
import datetime

def salvar_dados():
    item = entry_item.get()
    quantidade = entry_quantidade.get()
    valor = entry_valor.get()

    if item == "" or quantidade == "" or valor == "":
        return  # não salva se estiver vazio

    # cria um texto com data e hora do registro
    data = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")

    texto = f"{data} | Item: {item} | Quantidade: {quantidade} | Valor: R${valor}\n"

    with open("controle_pousada.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(texto)

    # limpa os campos depois de salvar
    entry_item.delete(0, END)
    entry_quantidade.delete(0, END)
    entry_valor.delete(0, END)

root = Tk()
root.title("Controle de Insumos - Pousada")

# TÍTULO
ttk.Label(root, text="Registro de Insumos da Pousada", font=("Arial", 14)).pack(pady=10)

# ITEM
ttk.Label(root, text="Nome do item usado:").pack()
entry_item = ttk.Entry(root)
entry_item.pack()

# QUANTIDADE
ttk.Label(root, text="Quantidade utilizada:").pack()
entry_quantidade = ttk.Entry(root)
entry_quantidade.pack()

# VALOR
ttk.Label(root, text="Valor gasto (R$):").pack()
entry_valor = ttk.Entry(root)
entry_valor.pack()

# BOTÃO SALVAR
ttk.Button(root, text="Salvar Registro", command=salvar_dados).pack(pady=10)

root.mainloop()
