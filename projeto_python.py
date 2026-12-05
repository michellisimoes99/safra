nome_programa = "PROJEÇÃO DE RECEITA/DESPESA - SAFRAS AGRÍCOLAS"

print(f"**** {nome_programa} ****")


#-----------------------------
#    CADASTRO DE SAFRAS
#-----------------------------

safras = []

numero_safra = 1

cadastrar_safra = "sim"

while cadastrar_safra == "sim":
    safra = {
        "numero": numero_safra,
        "produto": input("Produto: "),
        "area": float(input("Área plantada em ha: ")),
        "produtividade": float(input("Produtividade em saca/ha: ")),
        "preco_saca": float(input("Preço estimado da saca: R$ ")),
        "custo_produção": float(input("Custo estimado de produção: R$ ")),
        "mes_colheita": int(float(input("Mês previsto da colheita (1 a 12): "))),
        "ano_colheita": 2000 + int(input("Ano previsto da colheita (ex: 27 para 2027): ")),
    }

    safras.append(safra)

    numero_safra = numero_safra + 1

    cadastrar_safra = input(" Deseja cadastrar outra safra? sim ou não: ")

    while cadastrar_safra != "sim" and cadastrar_safra != "não":
        cadastrar_safra = input(" Resposta inválida. Deseja cadastrar outra safra? sim ou não: ")

#-----------------------------
# PROJEÇÃO DE RECEITA/DESPESA
#-----------------------------

for safra in safras:
    producao_prevista = safra["area"] * safra["produtividade"]
    receita_prevista = producao_prevista * safra["preco_saca"]
    resultado_previsto = receita_prevista - safra["custo_produção"]

    safra["producao_prevista"] = producao_prevista
    safra["receita_prevista"] = receita_prevista
    safra["resultado_previsto"] = resultado_previsto

#-----------------------------
#    CONSULTA DE SAFRAS
#-----------------------------

print(" \nSafras cadastradas: ")

for safra in safras:
    print(f"\n============ SAFRA {safra['numero']} ============"
         f"\nProduto: {safra['produto'].capitalize()}"
         f"\nColheita prevista: {safra['mes_colheita']}/{safra['ano_colheita']}"
         f"\nÁrea: {safra['area']:.2f} ha"
         f"\nProdutividade: {safra['produtividade']:.2f}"
         f"\nPreço da Saca: R$ {safra['preco_saca']:.2f}"
         f"\nProdução prevista: {safra['producao_prevista']:.2f} sacas"
         f"\nReceita prevista: R$ {safra['receita_prevista']:.2f}"
         f"\nResultado previsto: R$ {safra['resultado_previsto']:.2f}"
        )
    
print("\n========== FIM DA PROJEÇÃO ==========")
