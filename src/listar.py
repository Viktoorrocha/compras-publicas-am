import json

with open("data/raw/pregoes_am_2026-12-16_23.json") as f:
    dados = json.load(f)
    
for compra in dados["data"]:
    orgao = compra["orgaoEntidade"]["razaoSocial"]
    municipio = compra["unidadeOrgao"]["municipioNome"]
    valor = compra["valorTotalEstimado"]
    objeto = compra["objetoCompra"][:60]
    print(f"{municipio} | {orgao} | R$ {valor:,.2f} | {objeto}...")