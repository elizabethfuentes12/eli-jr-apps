import pytest
from app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def calcular(client, numero1, numero2, operacion):
    respuesta = client.post('/', data={'numero1': numero1, 'numero2': numero2, 'operacion': operacion})
    assert respuesta.status_code == 200
    return respuesta.get_data(as_text=True)


def test_suma_entera_sin_decimal(client):
    assert '<div class="resultado-valor">8</div>' in calcular(client, '3', '5', 'suma')


def test_acepta_decimales(client):
    assert '<div class="resultado-valor">6.5</div>' in calcular(client, '5.5', '1', 'suma')


def test_division_por_cero(client):
    assert 'No se puede dividir por cero' in calcular(client, '4', '0', 'division')


@pytest.mark.parametrize('numero1, numero2', [('', '2'), ('abc', '2'), ('nan', '2'), ('inf', '2')])
def test_entrada_invalida_no_da_error_500(client, numero1, numero2):
    assert 'Introduce dos números válidos' in calcular(client, numero1, numero2, 'suma')


def test_desbordamiento_no_muestra_inf(client):
    assert 'demasiado grande' in calcular(client, '1e308', '1e308', 'suma')


def test_formulario_permite_decimales(client):
    assert 'step="any"' in client.get('/').get_data(as_text=True)


def test_pagina_sin_imagenes_rotas(client):
    html = client.get('/').get_data(as_text=True)
    assert '<img' not in html
    assert '🦄' in html
    assert '🌈' in html
