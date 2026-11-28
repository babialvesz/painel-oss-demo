"""
Gera public/dados-local.json com dados 100% FICTÍCIOS para a versão de demonstração do painel.

Nenhum nome de unidade, OSS, contrato, CNES, CNPJ, SEI ou valor corresponde a dados reais.
As cidades e coordenadas são só aproximadas (sede do município), para o mapa ter onde desenhar.

Uso:  python scripts/gerar_dados_ficticios.py [semente]
"""
import json, random, sys, pathlib, datetime

SEMENTE = int(sys.argv[1]) if len(sys.argv) > 1 else 2026
rnd = random.Random(SEMENTE)

HOJE = datetime.date(2026, 11, 27)
MESES = [f'{a}-{m:02d}' for a in (2025, 2026) for m in range(1, 13) if f'{a}-{m:02d}' <= '2026-10']
NOMES_MES = ['JANEIRO', 'FEVEREIRO', 'MARÇO', 'ABRIL', 'MAIO', 'JUNHO', 'JULHO', 'AGOSTO', 'SETEMBRO', 'OUTUBRO', 'NOVEMBRO', 'DEZEMBRO']

OSS = [
    ('IVP', 'Instituto Vida Plena (fictício)'),
    ('FCM', 'Fundação Cuidar Mais (fictícia)'),
    ('ASR', 'Associação Saúde em Rede (fictícia)'),
    ('IHS', 'Instituto Horizonte de Saúde (fictício)'),
    ('SBV', 'Sociedade Bem Viver (fictícia)'),
]

# cidade, macro, geres, lat, lng (sede do município, aproximada)
CIDADES = [
    ('Recife', 'Metropolitana', 'I GERES', -8.05, -34.90), ('Olinda', 'Metropolitana', 'I GERES', -8.01, -34.86),
    ('Jaboatão dos Guararapes', 'Metropolitana', 'I GERES', -8.11, -35.02), ('Paulista', 'Metropolitana', 'I GERES', -7.94, -34.87),
    ('Cabo de Santo Agostinho', 'Metropolitana', 'I GERES', -8.29, -35.03), ('Limoeiro', 'Metropolitana', 'II GERES', -7.87, -35.45),
    ('Palmares', 'Metropolitana', 'III GERES', -8.68, -35.59), ('Caruaru', 'Agreste', 'IV GERES', -8.28, -35.97),
    ('Garanhuns', 'Agreste', 'V GERES', -8.89, -36.49), ('Arcoverde', 'Sertão', 'VI GERES', -8.42, -37.05),
    ('Salgueiro', 'Sertão', 'VII GERES', -8.07, -39.12), ('Petrolina', 'Vale do São Francisco e Araripe', 'VIII GERES', -9.39, -40.50),
    ('Ouricuri', 'Vale do São Francisco e Araripe', 'IX GERES', -7.88, -40.08), ('Afogados da Ingazeira', 'Sertão', 'X GERES', -7.75, -37.64),
    ('Serra Talhada', 'Sertão', 'XI GERES', -7.99, -38.30), ('Goiana', 'Metropolitana', 'XII GERES', -7.56, -35.00),
    ('Vitória de Santo Antão', 'Metropolitana', 'I GERES', -8.12, -35.29), ('Belo Jardim', 'Agreste', 'IV GERES', -8.34, -36.42),
]

# (sigla, nome, tipo, porte, cidade) — todos inventados
UNIDADES = [
    ('HRSA', 'Hospital Regional Serra Azul', 'Hospital', 'Grande Porte', 'Caruaru'),
    ('HMCV', 'Hospital Metropolitano Costa Verde', 'Hospital', 'Grande Porte', 'Recife'),
    ('HRVS', 'Hospital Regional Vale do Sol', 'Hospital', 'Grande Porte', 'Petrolina'),
    ('HRSP', 'Hospital Regional Sertão Profundo', 'Hospital', 'Médio Porte', 'Serra Talhada'),
    ('HMAR', 'Hospital da Mulher Aurora', 'Hospital', 'Médio Porte', 'Olinda'),
    ('HRPB', 'Hospital Regional Pedra Branca', 'Hospital', 'Médio Porte', 'Arcoverde'),
    ('HICA', 'Hospital Infantil Ciranda', 'Hospital', 'Médio Porte', 'Jaboatão dos Guararapes'),
    ('HRMA', 'Hospital Regional Mata Atlântica', 'Hospital', 'Médio Porte', 'Palmares'),
    ('HRCA', 'Hospital Regional Chapada do Araripe', 'Hospital', 'Médio Porte', 'Ouricuri'),
    ('HRMN', 'Hospital Regional Monte Novo', 'Hospital', 'Médio Porte', 'Garanhuns'),
    ('UPAMR', 'UPA Maré Alta', 'UPA', 'Porte III', 'Paulista'),
    ('UPAJB', 'UPA Jardim das Bromélias', 'UPA', 'Porte III', 'Recife'),
    ('UPAPC', 'UPA Ponte do Cais', 'UPA', 'Porte III', 'Cabo de Santo Agostinho'),
    ('UPACN', 'UPA Canaviais', 'UPA', 'Porte II', 'Vitória de Santo Antão'),
    ('UPAAL', 'UPA Alto da Lagoa', 'UPA', 'Porte II', 'Goiana'),
    ('UPAVL', 'UPA Vila das Flores', 'UPA', 'Porte II', 'Limoeiro'),
    ('UPAMD', 'UPA Mandacaru', 'UPA', 'Porte I', 'Salgueiro'),
    ('UPABR', 'UPA Brisa Mar', 'UPA', 'Porte I', 'Olinda'),
    ('UPAEAG', 'UPAE Agreste Verde', 'UPAE', 'Sem porte', 'Belo Jardim'),
    ('UPAESC', 'UPAE Sertão Central', 'UPAE', 'Sem porte', 'Afogados da Ingazeira'),
    ('UPAEVS', 'UPAE Vale do São Francisco', 'UPAE', 'Sem porte', 'Petrolina'),
    ('UPAEMT', 'UPAE Mata Norte', 'UPAE', 'Sem porte', 'Goiana'),
    ('UPAELM', 'UPAE Litoral Sul', 'UPAE', 'Sem porte', 'Palmares'),
    ('UPAEPL', 'UPAE Planalto', 'UPAE', 'Sem porte', 'Garanhuns'),
]
GRUPO = {'Hospital': 'Hospitais', 'UPA': 'UPAs', 'UPAE': 'UPAEs'}
CIDADE = {c[0]: c for c in CIDADES}

# Orçamento mensal de referência (R$) por tipo/porte
BASE = {'Grande Porte': 14e6, 'Médio Porte': 6.5e6, 'Porte III': 2.3e6, 'Porte II': 1.7e6, 'Porte I': 1.2e6, 'Sem porte': 1.1e6}

# Plano de contas (inventado, no formato "código nome"); folhas recebem peso
ITENS = {
    '1': 'Pessoal e encargos',
    '1.1': 'Salários', '1.1.1': 'Médicos', '1.1.2': 'Enfermagem', '1.1.3': 'Multiprofissional', '1.1.4': 'Administrativo',
    '1.2': 'Encargos sociais', '1.3': 'Benefícios', '1.4': 'Provisão de férias e 13º',
    '2': 'Serviços médicos terceirizados', '2.1': 'Plantões médicos (PJ)', '2.2': 'Exames de imagem', '2.3': 'Exames laboratoriais',
    '3': 'Materiais e medicamentos', '3.1': 'Medicamentos', '3.2': 'Materiais médico-hospitalares', '3.3': 'Gases medicinais', '3.4': 'OPME',
    '4': 'Alimentação', '4.1': 'Nutrição de pacientes', '4.2': 'Refeições de colaboradores',
    '5': 'Serviços de apoio', '5.1': 'Limpeza e higienização', '5.2': 'Lavanderia', '5.3': 'Vigilância', '5.4': 'Coleta de resíduos',
    '6': 'Manutenção', '6.1': 'Manutenção predial', '6.2': 'Engenharia clínica',
    '7': 'Utilidades', '7.1': 'Energia elétrica', '7.2': 'Água e esgoto', '7.3': 'Telefonia e internet',
    '8': 'Locações', '8.1': 'Locação de equipamentos', '8.2': 'Locação de veículos',
    '9': 'Tecnologia da informação', '9.1': 'Sistemas e licenças', '9.2': 'Suporte técnico',
    '10': 'Despesas administrativas', '10.1': 'Material de escritório', '10.2': 'Consultorias e assessorias',
    '11': 'Despesas financeiras e tributárias', '11.1': 'Tarifas bancárias', '11.2': 'Tributos',
    '12': 'Outras despesas', '12.1': 'Seguros', '12.2': 'Diversas',
}
PESOS = {
    '1.1.1': 14, '1.1.2': 13, '1.1.3': 5, '1.1.4': 4, '1.2': 8, '1.3': 2.5, '1.4': 3,
    '2.1': 9, '2.2': 3, '2.3': 2.5, '3.1': 6, '3.2': 5, '3.3': 1.2, '3.4': 1.5,
    '4.1': 2.5, '4.2': 1.5, '5.1': 3.5, '5.2': 1.2, '5.3': 1.8, '5.4': 0.6,
    '6.1': 1.2, '6.2': 1.4, '7.1': 2.2, '7.2': 0.5, '7.3': 0.3, '8.1': 1.3, '8.2': 0.4,
    '9.1': 0.9, '9.2': 0.5, '10.1': 0.3, '10.2': 0.8, '11.1': 0.15, '11.2': 0.4, '12.1': 0.2, '12.2': 0.35,
}
SAZ_MES = {1: 0.99, 2: 0.98, 3: 1.0, 4: 1.01, 5: 1.025, 6: 1.03, 7: 1.02, 8: 1.01, 9: 1.0, 10: 1.0, 11: 0.995, 12: 1.02}

br = lambda d: d.strftime('%d/%m/%Y')


def montar_unidades():
    out = []
    for k, (sigla, nome, tipo, porte, cidade) in enumerate(UNIDADES):
        oss = OSS[k % len(OSS)][0]
        cg = f'CG {k + 1:03d}/{rnd.choice([2021, 2022, 2023, 2024, 2025])}'
        out.append({
            'sigla': sigla, 'nome': nome, 'tipo': tipo, 'porte': porte, 'cidade': cidade, 'oss': oss, 'cg': cg,
            'aba': f'{sigla} - {cg}', 'codigo': str(1100 + k * 7),
            # perfil financeiro: saudavel, apertado, deficitario, piorando, recuperando
            'perfil': rnd.choices(['saudavel', 'apertado', 'deficitario', 'piorando', 'recuperando'], [6, 3, 2, 2, 2])[0],
            'escala': BASE[porte] * rnd.uniform(0.8, 1.2),
            'pesos': {c: p * rnd.uniform(0.7, 1.35) for c, p in PESOS.items()},
            'atrasa': rnd.random() < 0.15,
        })
    return out


def margem(perfil, i, n):
    t = i / max(n - 1, 1)
    return {
        'saudavel': 0.06, 'apertado': 0.012, 'deficitario': -0.06,
        'piorando': 0.04 - 0.11 * t, 'recuperando': -0.07 + 0.10 * t,
    }[perfil] + rnd.gauss(0, 0.018)


def financeiro(unidades):
    valores = []
    for u in unidades:
        # última competência entregue: algumas unidades estão atrasadas
        ultimo = '2026-08' if u['atrasa'] else '2026-10'
        meses = [m for m in MESES if m <= ultimo]
        if u['sigla'] == 'UPAEPL':  # unidade nova, começou em 2025-07
            meses = [m for m in meses if m >= '2025-07']
        u['meses'] = meses
        tot_pesos = sum(u['pesos'].values())
        for i, comp in enumerate(meses):
            mes = int(comp[5:])
            rep = u['escala'] * (1.04 if comp >= '2026' else 1.0)
            orec = rep * rnd.uniform(0.002, 0.012)
            rec = rep + orec
            desp = rec * (1 - margem(u['perfil'], i, len(meses))) * SAZ_MES[mes] / 1.01
            folhas = {}
            for c, p in u['pesos'].items():
                v = desp * p / tot_pesos * rnd.uniform(0.9, 1.1)
                if c == '1.4' and mes == 12:
                    v *= 2.4  # 13º salário
                folhas[c] = v
            soma = sum(folhas.values())
            folhas = {c: v * desp / soma for c, v in folhas.items()}
            todos = dict(folhas)
            for c, v in folhas.items():
                partes = c.split('.')
                for n in range(1, len(partes)):
                    pai = '.'.join(partes[:n])
                    todos[pai] = todos.get(pai, 0) + v
            for c, v in todos.items():
                valores.append([u['aba'], comp, c, round(v, 2)])
            valores += [
                [u['aba'], comp, 'REC', round(rec, 2)], [u['aba'], comp, 'REP', round(rep, 2)],
                [u['aba'], comp, 'OREC', round(orec, 2)], [u['aba'], comp, 'DESP', round(desp, 2)],
                [u['aba'], comp, 'RES', round(rec - desp, 2)],
            ]
    return valores


def descontos(unidades):
    linhas = [['DESCONTOS, DEVOLUÇÕES E COMPENSAÇÕES (DADOS FICTÍCIOS)'],
              ['UNIDADE', 'COMPETÊNCIA', 'VALOR', 'OBJETO CONTRATUAL', 'SEI', 'CLASSIFICAÇÃO', 'JUSTIFICATIVA']]
    objetos = ['Custeio', 'Leitos de UTI', 'Sazonalidade', 'Serviço de hemodiálise', 'Ambulatório']
    motivos = [
        ('Desconto', 'Meta de produção não atingida no período'),
        ('Desconto', 'Indicador de qualidade abaixo do pactuado'),
        ('Devolução', 'Saldo não utilizado de recurso de investimento'),
        ('Compensação', 'Ajuste de repasse pago a maior em competência anterior'),
        ('Abatimento', 'Leitos contratados não disponibilizados'),
    ]
    for u in unidades:
        for comp in rnd.sample(MESES[:-1], rnd.randint(0, 4)):
            classe, just = rnd.choice(motivos)
            valor = round(u['escala'] * rnd.uniform(0.004, 0.035), 2)
            a, m = comp.split('-')
            linhas.append([f"{u['codigo']} - {u['nome']}", f'{m}/{a}', valor, rnd.choice(objetos),
                           f'0000{rnd.randint(1000000, 9999999)}.{rnd.randint(100, 999)}/{a}-{rnd.randint(10, 99)}', classe, just])
    return linhas


def entregas(unidades):
    cab = ['TIPO', 'OSS', 'ANO', 'UNIDADE'] + ['Janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho',
                                              'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro']
    linhas = [['CRONOGRAMA DE ENTREGA DAS PRESTAÇÕES DE CONTAS (DADOS FICTÍCIOS)'], cab]
    for u in unidades:
        for ano in (2025, 2026):
            linha = [u['tipo'], u['oss'], ano, f"{u['nome']} - {u['sigla']}"]
            for m in range(1, 13):
                comp = f'{ano}-{m:02d}'
                if comp not in u['meses']:
                    linha.append('N/H' if comp < (u['meses'][0] if u['meses'] else '0') else '')
                    continue
                base = datetime.date(ano + (m == 12), 1 if m == 12 else m + 1, 25)
                desvio = rnd.choices([-rnd.randint(1, 10), 0, rnd.randint(1, 20)], [12, 2, 1 + 4 * u['atrasa']])[0]
                linha.append(br(base + datetime.timedelta(days=desvio)))
            linhas.append(linha)
    return linhas


def projecao(unidades):
    cab = ['Competência', 'Tipo', 'OSS', 'Unidade', 'Contrato CEO', 'CNPJ', 'Ficha', 'Objeto Contratual', 'Fonte',
           'Projeção', 'Descontos', 'Projeção após Desconto', 'Semana de Pagamento', 'O.B.',
           'Saldo à Pagar Provisão Futura', 'Saldo à Pagar OSS', 'SEI', 'Pendência', 'Empenho']
    linhas = [cab]
    for u in unidades:
        for m in range(1, 13):
            comp = f'2026-{m:02d}'
            for objeto, fonte, frac in [('Custeio', '0101', 0.85), ('Custeio', '0242', 0.15)]:
                proj = round(u['escala'] * 1.04 * frac, 2)
                desc = round(proj * rnd.uniform(0.005, 0.03), 2) if rnd.random() < 0.15 else 0
                pago = comp <= '2026-10' and rnd.random() < 0.93
                semana = rnd.choice(['1ª Semana', '2ª Semana', '3ª Semana', '4ª Semana']) if rnd.random() > 0.08 else 'RISCO'
                linhas.append([
                    f'Competência {NOMES_MES[m - 1].capitalize()}', u['tipo'].upper(), u['oss'], f"{u['codigo']} - {u['nome']}",
                    f"{rnd.randint(100, 999)}/2026", '00.000.000/0001-00', u['codigo'], objeto, fonte,
                    proj, desc, round(proj - desc, 2), semana, f'2026OB{rnd.randint(10000, 99999)}' if pago else '',
                    0, 0 if pago else round(proj - desc, 2), '',
                    'Aguardando certidão de regularidade' if not pago and rnd.random() < 0.3 else '', '',
                ])
    return linhas


def sazonalidade(unidades):
    cab = ['Unidade de saúde', 'Reforço de RH', 'N.° de leitos', 'Situação', '', 'Tipo de leito', '', '', '', '', '',
           'Início dos leitos', 'Desmobilização de leitos', 'Desmobilização do reforço de RH']
    sub = ['', '', '', 'Conversão', 'Incremento', 'Sala amarela', 'Sala vermelha', 'Enfermaria neonatal',
           'Enfermaria pediátrica', 'UTI neonatal', 'UTI pediátrica', '', '', '']
    linhas = [['SAZONALIDADE 2026 – LEITOS E REFORÇO DE RH (DADOS FICTÍCIOS)'], cab, sub]
    escolhidas = [u for u in unidades if u['tipo'] in ('Hospital', 'UPA')]
    for u in rnd.sample(escolhidas, 9):
        tipos = ['', '', '', '', '', '']
        if u['tipo'] == 'UPA':
            k = rnd.choice([0, 1])
        else:
            k = rnd.choice([3, 4, 5])
        tipos[k] = 'X'
        conv = rnd.random() < 0.5
        inicio = datetime.date(2026, rnd.choice([4, 5]), rnd.randint(1, 28))
        fim = inicio + datetime.timedelta(days=rnd.randint(90, 240))
        linhas.append([u['nome'], 'X' if rnd.random() < 0.7 else '', rnd.choice([4, 6, 8, 10, 12, 15]),
                       'X' if conv else '', '' if conv else 'X', *tipos,
                       inicio.strftime('%d/%m/%y'), fim.strftime('%d/%m/%y'), (fim - datetime.timedelta(days=10)).strftime('%d/%m/%y')])
    linhas.append(['Total de unidades'])
    return linhas


IND = {
    'Hospital': [('Saídas hospitalares', 1100), ('Cirurgias eletivas', 260), ('Atendimentos de urgência', 3200),
                 ('Consultas ambulatoriais', 2400), ('SADT externo', 1500)],
    'UPA': [('Atendimentos médicos', 7500), ('Classificação de risco', 8200), ('Exames laboratoriais', 4100),
            ('Raio-X', 1300)],
    'UPAE': [('Consultas médicas especializadas', 3800), ('Consultas multiprofissionais', 2600),
             ('Exames de imagem', 900), ('Pequenas cirurgias', 120)],
}
FATOR = {'Grande Porte': 2.0, 'Médio Porte': 1.0, 'Porte III': 1.3, 'Porte II': 1.0, 'Porte I': 0.7, 'Sem porte': 1.0}


def producao(unidades):
    cab = ['Ano', 'Tipo', 'MACRO', 'GERES', 'OSS', 'Unidade', 'C.G.', 'Indicador', 'Mês', 'Meta', 'Produção', '%', 'Status_Meta']
    linhas = [cab]
    for u in unidades:
        _, macro, geres, _, _ = CIDADE[u['cidade']]
        desempenho = rnd.uniform(0.86, 1.12)
        for ind, meta_base in IND[u['tipo']]:
            meta = round(meta_base * FATOR[u['porte']] * rnd.uniform(0.85, 1.15))
            tend = rnd.uniform(-0.04, 0.05)
            for i, comp in enumerate(MESES):
                ano, m = comp.split('-')
                if comp < u['meses'][0]:
                    continue
                if comp > u['meses'][-1]:
                    prod = ''
                else:
                    prod = round(meta * (desempenho + tend * i / len(MESES)) * SAZ_MES[int(m)] * rnd.uniform(0.9, 1.1))
                pct = round(prod / meta, 4) if prod != '' else ''
                status = '' if prod == '' else ('Cumprida' if prod >= meta else 'Não cumprida')
                linhas.append([int(ano), u['tipo'], macro, geres, u['oss'], u['nome'], u['cg'], ind,
                               NOMES_MES[int(m) - 1], meta, prod, pct, status])
    return linhas


def cadastro(unidades):
    cab = ['OSS', 'UNIDADE', 'CONTRATO', 'TIPO', 'MACRO', 'GERES', 'CIDADE', 'VIGÊNCIA ATUAL', 'SITUAÇÃO', 'CNES',
           'CNPJ UNIDADE', 'ENDEREÇO COMPLETO', 'LATITUDE', 'LONGITUDE']
    linhas = [cab]
    for k, u in enumerate(unidades):
        cidade, macro, geres, lat, lng = CIDADE[u['cidade']]
        linhas.append([u['oss'], u['nome'], u['cg'], u['tipo'], macro, geres, cidade, '01/01/2025 a 31/12/2029',
                       'Em funcionamento', f'99{k:05d}', '00.000.000/0001-00', f'Endereço fictício, {cidade} - PE',
                       round(lat + rnd.uniform(-0.04, 0.04), 5), round(lng + rnd.uniform(-0.04, 0.04), 5)])
    oss = [['Sigla', 'Razão social', 'CNPJ']] + [[s, r, '00.000.000/0001-00'] for s, r in OSS]
    return linhas, oss


def main():
    unidades = montar_unidades()
    valores = financeiro(unidades)
    cad, oss = cadastro(unidades)
    saida = {
        'atualizado': '27/11/2026 06:00',
        'unidades': sorted([{'aba': u['aba'], 'nome': u['nome'], 'oss': u['oss'], 'grupo': GRUPO[u['tipo']], 'porte': u['porte']}
                            for u in unidades], key=lambda x: x['nome']),
        'itens': [{'c': c, 'n': n} for c, n in ITENS.items()],
        'valores': valores,
        'descontosLinhas': descontos(unidades),
        'entregasLinhas': entregas(unidades),
        'projecaoLinhas': projecao(unidades),
        'sazonalidadeLinhas': sazonalidade(unidades),
        'producaoLinhas': producao(unidades),
        'cadastroLinhas': cad,
        'ossLinhas': oss,
    }
    destino = pathlib.Path(__file__).resolve().parent.parent / 'public' / 'dados-local.json'
    destino.write_text(json.dumps(saida, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    print(f'Unidades: {len(unidades)} | valores: {len(valores)} | produção: {len(saida["producaoLinhas"]) - 1} linhas')
    print(f'Gerado: {destino} ({destino.stat().st_size // 1024} KB)')


if __name__ == '__main__':
    main()
