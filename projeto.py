# Passo 1 entrar no sistema da empresa
# Passo 2 fazer login
# Passo 3 abrir a base de dados para saber os produtos a cadastrar (importar o arquivo)
# Passo 4 cadastrar 1 produto
# Passo 5 repetir o passo 4 ate terminar a lista de produtos

import pyautogui
import time
import pandas

# passo 1

# pyautogui.click -> clica
# pyautogui.write -> escreve texto
# pyautogui.press -> pressiona
# pyautogui.hotkey-> atalho
pyautogui.PAUSE = 0.5


pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")
time.sleep(3)
# passo 2

pyautogui.click(x=610, y=463)
pyautogui.write("la131509@gmail.com")
pyautogui.press("tab")
pyautogui.write("manga")
pyautogui.press("tab")
pyautogui.press("enter")
time.sleep(5)

# passo 3

tabela = pandas.read_csv("produtos.csv")
print(tabela)


# passo 4
for linha in tabela.index:
    pyautogui.click(x=603, y=323)
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab")
    pyautogui.press("enter")
pyautogui.scroll(5000)
