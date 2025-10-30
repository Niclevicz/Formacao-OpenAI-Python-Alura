
import pytest
import json
import pandas as pd
from twitch_analytics.data_analytics import dataanalytics #type: ignorepytest

@pytest.fixture
def sample_data():
    # Fixture para criar um DataFrame de amostra
    data = {
        'Channel': ['Streamer1', 'Streamer2', 'Streamer1'],
        'Average viewers': [100, 200, 150],
        'Watch time(Minutes)': [1000, 2000, 1500],
        'Stream time(minutes)': [10, 20, 15]
    }
    return pd.DataFrame(data)

@pytest.fixture
def analytics(sample_data):
    # Fixture que inicializa a classe dataanalytics com os dados de amostra
    return dataanalytics(sample_data)

def test_getStreamerStats_success(analytics):
    # Testa o caso de sucesso para um streamer válido
    stats_json = analytics.getStreamerStats('Streamer1')
    stats = json.loads(stats_json)
    assert stats["average_viewers"] == 125
    assert stats["total_watch_time"] == 2500
    assert stats["stream_time"] == 25

def test_getStreamerStats_failure(analytics, capsys):
    # Testa o caso de falha para um streamer inválido
    stats_json = analytics.getStreamerStats('')
    stats = json.loads(stats_json)
    assert stats["average_viewers"] == 0
    assert stats["total_watch_time"] == 0
    assert stats["stream_time"] == 0

    # Captura das saídas impressas
    captured = capsys.readouterr()
    assert "Nome do streamer inválido" in captured.out
