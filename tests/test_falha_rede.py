"""Injecao de falha de rede repetivel (piso A132, equivalente toxiproxy).

Um proxy TCP local faz o papel do toxiproxy: o toxic de latencia atrasa
a resposta alem do timeout do cliente e o toxic de corte fecha a
conexao no meio. O cliente de prova usa timeout curto e retry com
limite de 2 tentativas; a degradacao precisa ser visivel como erro
nomeado, nunca como veredito inventado, e a recuperacao acontece sem
reiniciar nada quando o toxic sai.
"""

import http.client
import http.server
import socket
import threading
import time

import pytest


class _Origem(http.server.BaseHTTPRequestHandler):
    def do_GET(self):  # noqa: N802 - nome exigido pela stdlib
        corpo = b'{"ok": true}'
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def log_message(self, format, *args):
        pass


class ProxyComToxic:
    """Proxy de um salto com toxic de latencia e de corte comutaveis."""

    def __init__(self, porta_origem):
        self.porta_origem = porta_origem
        self.latencia_s = 0.0
        self.cortar = False
        self._servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self._servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self._servidor.bind(("127.0.0.1", 0))
        self._servidor.listen(8)
        self.porta = self._servidor.getsockname()[1]
        self._fio = threading.Thread(target=self._aceitar, daemon=True)
        self._fio.start()

    def _aceitar(self):
        while True:
            try:
                cliente, _ = self._servidor.accept()
            except OSError:
                return
            threading.Thread(target=self._atender, args=(cliente,), daemon=True).start()

    def _atender(self, cliente):
        try:
            if self.cortar:
                cliente.close()
                return
            pedido = cliente.recv(65536)
            if self.latencia_s:
                time.sleep(self.latencia_s)
            with socket.create_connection(("127.0.0.1", self.porta_origem), timeout=5) as origem:
                origem.sendall(pedido)
                while True:
                    bloco = origem.recv(65536)
                    if not bloco:
                        break
                    cliente.sendall(bloco)
        except OSError:
            pass
        finally:
            cliente.close()

    def fechar(self):
        self._servidor.close()


def _buscar_com_retry(porta, tentativas=2, timeout=0.4):
    """Cliente com timeout e retry limitado; erro final e nomeado."""
    ultimo_erro = None
    for _ in range(tentativas):
        conexao = http.client.HTTPConnection("127.0.0.1", porta, timeout=timeout)
        try:
            conexao.request("GET", "/health")
            resposta = conexao.getresponse()
            corpo = resposta.read()
            if resposta.status == 200:
                return corpo
            ultimo_erro = OSError(f"status {resposta.status}")
        except OSError as erro:
            ultimo_erro = erro
        finally:
            conexao.close()
    raise ConnectionError(f"rede degradada apos {tentativas} tentativas: {ultimo_erro}")


@pytest.fixture()
def proxy():
    origem = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _Origem)
    threading.Thread(target=origem.serve_forever, daemon=True).start()
    instancia = ProxyComToxic(origem.server_address[1])
    yield instancia
    instancia.fechar()
    origem.shutdown()


def test_sem_toxic_responde(proxy):
    assert b'"ok": true' in _buscar_com_retry(proxy.porta)


def test_simula_latencia_e_timeout_visivel(proxy):
    proxy.latencia_s = 1.5  # toxic latency acima do timeout de 0.4s
    with pytest.raises(ConnectionError, match="rede degradada"):
        _buscar_com_retry(proxy.porta)
    proxy.latencia_s = 0.0
    assert b'"ok": true' in _buscar_com_retry(proxy.porta)


def test_simula_corte_e_recuperacao(proxy):
    proxy.cortar = True  # toxic de corte: conexao fechada sem resposta
    with pytest.raises(ConnectionError, match="rede degradada"):
        _buscar_com_retry(proxy.porta)
    proxy.cortar = False
    assert b'"ok": true' in _buscar_com_retry(proxy.porta)
