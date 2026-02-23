"""
# PROJETO 1 — PROMPT PACKER (BÁSICO)

## Criar um programa que recebe (via terminal):
- role
- tom de voz
- tarefa
- número máximo de palavras

## Regras obrigatórias:
- O programa deve montar um prompt final usando f-strings, no formato:
  - Role: ...
  - Tom de voz: ...
  - Tarefa: ...
  - Instruções: ...
- O programa deve estimar a quantidade de palavras do prompt final usando a heurística:
  - 1 palavra ≈ 6.11 caracteres
- O programa deve checar se a quantidade estimada de palavras ficou dentro de uma faixa aceitável:
  - entre (máximo de palavras - 10) e (máximo de palavras + 10)

## Esse programa deve retornar:
- prompt final (string)
- quantidade de palavras estimada (float ou int)
- está dentro do intervalo aceitável? (bool)
"""

# Recebendo os dados do usuário
role = input("Digite o cargo: ")
tom_de_voz = input("Digite o tom de voz: ")
tarefa = input("Digite a tarefa: ")
numero_max_palavras = int(input("Digite o número máximo de palavras: "))

# Fazendo o prompt
SYSYEM_PROMPT = f"""
# cargo
Você é um {role} com mais de 15 anos de experiência.

# tom de voz
Você segue estritamente esse tom de voz {tom_de_voz}.

# tarefa
Execute sempre usando {tarefa}

# instruções
Pense sempre passo a passo para resolver as tarefas solicitadas.
"""

# Quantidade de palavras estimadas
numero_caracteres_prompt = len(SYSYEM_PROMPT)
numero_estimado_palavras = numero_caracteres_prompt/6.11

# Ta dentro do intervalo confiavel?
intervalo = numero_max_palavras - 10 <= numero_estimado_palavras <= numero_max_palavras + 10

# Exibir resultados na tela
print(SYSYEM_PROMPT)
print("/n")
print(numero_estimado_palavras)
print("/n")
print(intervalo)