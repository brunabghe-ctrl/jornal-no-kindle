"""Previsão do tempo hora a hora pela Open-Meteo (grátis, sem cadastro).

Uso:
  python3 tempo.py --cidade "Toronto"              # descobre latitude, longitude e fuso
  python3 tempo.py LAT LON FUSO [hoje|amanha]      # previsão do dia

Imprime JSON com máxima, mínima, sensação mínima, neve, chuva e as horas das 6h às 23h.
"""
import json
import sys
import urllib.parse
import urllib.request


def baixar(url, tentativas=5):
    """Baixa o JSON. Se o serviço pedir pra esperar (erro 429, comum em servidores na nuvem),
    tenta de novo com intervalos cada vez maiores."""
    import time
    import urllib.error
    for i in range(tentativas):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "jornal-no-kindle"})
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504) or i == tentativas - 1:
                raise
        except urllib.error.URLError:
            if i == tentativas - 1:
                raise
        time.sleep(5 * 2 ** i)


def achar_cidade(nome):
    q = urllib.parse.urlencode({"name": nome, "count": 5, "language": "pt", "format": "json"})
    d = baixar("https://geocoding-api.open-meteo.com/v1/search?" + q)
    return [
        {k: c.get(k) for k in ("name", "admin1", "country", "latitude", "longitude", "timezone")}
        for c in d.get("results", [])
    ]


def previsao(lat, lon, fuso, dia="amanha"):
    q = urllib.parse.urlencode({
        "latitude": lat, "longitude": lon, "timezone": fuso, "forecast_days": 2,
        "hourly": "temperature_2m,apparent_temperature,precipitation_probability,snowfall,wind_speed_10m",
        "daily": "temperature_2m_max,temperature_2m_min,apparent_temperature_min,snowfall_sum,precipitation_sum,sunrise,sunset",
    })
    d = baixar("https://api.open-meteo.com/v1/forecast?" + q)
    i = 1 if dia == "amanha" else 0
    dd, h = d["daily"], d["hourly"]
    horas = []
    for t, temp, sens, chuva, neve, vento in zip(h["time"], h["temperature_2m"], h["apparent_temperature"],
                                                  h["precipitation_probability"], h["snowfall"], h["wind_speed_10m"]):
        if t.startswith(dd["time"][i]) and 6 <= int(t[11:13]) <= 23:
            horas.append({"hora": t[11:16], "temp": temp, "sensacao": sens, "chuva_%": chuva,
                          "neve_cm": neve, "vento_kmh": vento})
    return {
        "data": dd["time"][i],
        "max": dd["temperature_2m_max"][i], "min": dd["temperature_2m_min"][i],
        "sensacao_min": dd["apparent_temperature_min"][i],
        "neve_cm": dd["snowfall_sum"][i], "chuva_mm": dd["precipitation_sum"][i],
        "nascer_do_sol": dd["sunrise"][i][11:], "por_do_sol": dd["sunset"][i][11:],
        "horas": horas,
        "fonte": "Open-Meteo",
    }


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--cidade"]:
        print(json.dumps(achar_cidade(" ".join(a[1:])), ensure_ascii=False, indent=1))
    elif len(a) >= 3:
        print(json.dumps(previsao(a[0], a[1], a[2], a[3] if len(a) > 3 else "amanha"), ensure_ascii=False, indent=1))
    else:
        print(__doc__)
        sys.exit(1)
