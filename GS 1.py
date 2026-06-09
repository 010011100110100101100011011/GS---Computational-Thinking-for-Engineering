
# Integrantes: Nicolas Yan Longman Dias - RM 572991 | Munir Floresti Assis - RM 569917

# =============================================================================
# SPACE MODULE MONITORING SYSTEM - OrbitalTech
# =============================================================================
# Este programa simula um sistema de monitoramento de um módulo espacial.
# Ele lê dados de 5 sensores por ciclo e verifica se alguma leitura é crítica.
# No final, exibe estatísticas e classifica o estado geral do módulo.
# =============================================================================

print("=== SPACE MODULE MONITORING SYSTEM ===")
print()

# -------------------------------------------------
# ENTRADA: quantidade de ciclos (mínimo 3)
# -------------------------------------------------
# Pedimos ao usuário quantos ciclos de leitura quer fazer.
# Usamos um while para garantir que ele informe no mínimo 3.

quantidade_ciclos = 0
while quantidade_ciclos < 3:
    quantidade_ciclos = int(input("Quantos ciclos de leitura deseja realizar? (mínimo 3): "))
    if quantidade_ciclos < 3:
        print("Por favor, informe um valor mínimo de 3 ciclos.")

# -------------------------------------------------
# VARIÁVEIS ACUMULADORAS E DE CONTROLE
# -------------------------------------------------
# Usamos variáveis para guardar somas, máximos e mínimos
# sem precisar de listas (como pede o enunciado).

# Somas (para calcular média no final)
soma_vibracao    = 0.0
soma_temperatura = 0.0
soma_latencia    = 0.0
soma_cpu         = 0.0

# Máximos — começamos com um valor muito pequeno para qualquer leitura ser maior
max_vibracao    = -999999.0
max_temperatura = -999999.0
max_latencia    = -999999.0
max_cpu         = -999999.0

# Mínimos — começamos com um valor muito grande para qualquer leitura ser menor
min_vibracao    = 999999.0
min_temperatura = 999999.0
min_latencia    = 999999.0
min_cpu         = 999999.0

# Contadores
total_leituras  = 0   # total de leituras individuais realizadas (vibração, temp, latência por ponto + CPU)
total_criticas  = 0   # quantas dessas leituras foram críticas

# Vamos guardar os alertas em uma string para exibir no relatório final
alertas = ""

# -------------------------------------------------
# LOOP PRINCIPAL DE CICLOS
# -------------------------------------------------

ciclo = 1
while ciclo <= quantidade_ciclos:
    print()
    print(f"--- Ciclo {ciclo} ---")

    # Cada ciclo percorre os 5 pontos de monitoramento com um while interno
    ponto = 1
    while ponto <= 5:

        # Montamos o nome do sensor (S1, S2, S3, S4, S5)
        nome_ponto = "S" + str(ponto)

        print(f"\n  Ponto {nome_ponto}")

        # --- Vibração ---
        vibracao = float(input(f"  Vibração (g): "))
        soma_vibracao += vibracao
        total_leituras += 1

        # Atualiza máximo e mínimo de vibração
        if vibracao > max_vibracao:
            max_vibracao = vibracao
        if vibracao < min_vibracao:
            min_vibracao = vibracao

        # Verifica condição crítica: maior que 5.0 ou menor que -5.0
        if vibracao > 5.0 or vibracao < -5.0:
            total_criticas += 1
            alerta = f"ALERTA: Vibração crítica de {vibracao:.2f}g detectada no ponto {nome_ponto} (ciclo {ciclo})!"
            print("  *** " + alerta)
            alertas += alerta + "\n"

        # --- Temperatura ---
        temperatura = float(input(f"  Temperatura (°C): "))
        soma_temperatura += temperatura
        total_leituras += 1

        if temperatura > max_temperatura:
            max_temperatura = temperatura
        if temperatura < min_temperatura:
            min_temperatura = temperatura

        # Condição crítica: abaixo de -150°C ou acima de 120°C
        if temperatura < -150.0 or temperatura > 120.0:
            total_criticas += 1
            alerta = f"ALERTA: Temperatura crítica de {temperatura:.2f}°C detectada no ponto {nome_ponto} (ciclo {ciclo})!"
            print("  *** " + alerta)
            alertas += alerta + "\n"

        # --- Latência ---
        latencia = float(input(f"  Latência (ms): "))
        soma_latencia += latencia
        total_leituras += 1

        if latencia > max_latencia:
            max_latencia = latencia
        if latencia < min_latencia:
            min_latencia = latencia

        # Condição crítica: maior que 800ms
        if latencia > 800.0:
            total_criticas += 1
            alerta = f"ALERTA: Latência crítica de {latencia:.2f}ms detectada no ponto {nome_ponto} (ciclo {ciclo})!"
            print("  *** " + alerta)
            alertas += alerta + "\n"

        ponto += 1  # avança para o próximo ponto de monitoramento

    # --- Uso de CPU (leitura geral do módulo, fora do loop de pontos) ---
    print()
    cpu = float(input("  Uso de CPU do computador de bordo (%): "))
    soma_cpu += cpu
    total_leituras += 1

    if cpu > max_cpu:
        max_cpu = cpu
    if cpu < min_cpu:
        min_cpu = cpu

    # Condição crítica: maior que 85%
    if cpu > 85.0:
        total_criticas += 1
        alerta = f"ALERTA: Uso de CPU crítico de {cpu:.2f}% detectado (ciclo {ciclo})!"
        print("  *** " + alerta)
        alertas += alerta + "\n"

    ciclo += 1  # avança para o próximo ciclo

# -------------------------------------------------
# CÁLCULO DAS MÉDIAS
# -------------------------------------------------
# Total de leituras de vibração, temperatura e latência = 5 pontos × quantidade_ciclos
# Total de leituras de CPU = 1 por ciclo × quantidade_ciclos

total_leituras_sensor = 5 * quantidade_ciclos  # para vibração, temperatura e latência
total_leituras_cpu    = quantidade_ciclos       # para CPU

media_vibracao    = soma_vibracao    / total_leituras_sensor
media_temperatura = soma_temperatura / total_leituras_sensor
media_latencia    = soma_latencia    / total_leituras_sensor
media_cpu         = soma_cpu         / total_leituras_cpu

# -------------------------------------------------
# CLASSIFICAÇÃO DO ESTADO GERAL
# -------------------------------------------------
# Calcula porcentagem de leituras críticas em relação ao total

porcentagem_criticas = (total_criticas / total_leituras) * 100

if porcentagem_criticas > 30:
    estado_geral = "ESTADO GERAL: RISCO ELEVADO – Acionar protocolo de emergência"
elif porcentagem_criticas >= 10:
    estado_geral = "ESTADO GERAL: ATENÇÃO – Monitoramento intensificado recomendado"
else:
    estado_geral = "ESTADO GERAL: NORMAL – Módulo operando dentro dos limites de segurança"

# -------------------------------------------------
# RELATÓRIO FINAL
# -------------------------------------------------

print()
print("=" * 50)
print("=== RELATÓRIO FINAL ===")
print(f"Ciclos realizados: {quantidade_ciclos}")
print("=" * 50)

# 1. Alertas críticos
print()
print("--- ALERTAS CRÍTICOS ---")
if alertas == "":
    print("Nenhum alerta crítico detectado.")
else:
    print(alertas)

# 2. Estatísticas por parâmetro
print("--- ESTATÍSTICAS POR PARÂMETRO ---")
print(f"Vibração    -> Média: {media_vibracao:.2f} g    | Máx: {max_vibracao:.2f} g    | Mín: {min_vibracao:.2f} g")
print(f"Temperatura -> Média: {media_temperatura:.2f} °C  | Máx: {max_temperatura:.2f} °C  | Mín: {min_temperatura:.2f} °C")
print(f"Latência    -> Média: {media_latencia:.2f} ms  | Máx: {max_latencia:.2f} ms  | Mín: {min_latencia:.2f} ms")
print(f"Uso de CPU  -> Média: {media_cpu:.2f} %   | Máx: {max_cpu:.2f} %   | Mín: {min_cpu:.2f} %")

# 3. Estado geral
print()
print(f"Leituras críticas: {total_criticas} de {total_leituras} ({porcentagem_criticas:.2f}%)")
print()
print(estado_geral)
print("=" * 50)