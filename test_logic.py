def calculate_return_time(hours, minutes):
    total_minutes = hours * 60 + minutes + (11 * 60)
    total_minutes = total_minutes % (24 * 60)
    h_retorno = total_minutes // 60
    m_retorno = total_minutes % 60
    return f"{h_retorno:02d}:{m_retorno:02d}"

test_cases = [
    ("22:40", "09:40"),  # Noite -> Manhã
    ("01:00", "12:00"),  # Madrugada -> Tarde
    ("13:30", "00:30"),  # Tarde -> Madrugada
    ("11:00", "22:00"),  # Manhã -> Noite
    ("00:00", "11:00"),  # Meia-noite -> Manhã
    ("23:59", "10:59"),  # Quase meia-noite -> Manhã
]

for start, expected in test_cases:
    h, m = map(int, start.split(':'))
    result = calculate_return_time(h, m)
    status = "OK" if result == expected else f"ERRO (Esperado {expected}, obteve {result})"
    print(f"Saída: {start} | Retorno: {result} | {status}")
