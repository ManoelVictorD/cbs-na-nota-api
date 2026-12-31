// Nucleo JS espelhado da API: mesma obrigacao, mesmo veredito.
function obrigacao(regime, documento, data) {
  if (regime === 'mei') return 'nao-se-aplica';
  if (documento === 'nfse' && (regime === 'simples' || regime === 'simples-hibrido')) {
    return data >= '2027-01-01' ? 'obrigatorio' : 'preparar';
  }
  if ((documento === 'nfe-55' || documento === 'nfce-65') && regime === 'regular') {
    return data >= '2026-08-03' ? 'obrigatorio' : 'ainda-nao-vigente';
  }
  return data >= '2027-01-01' ? 'obrigatorio' : 'preparar';
}
function validar(regime, documento, data, cbs, ibs) {
  const situacao = obrigacao(regime, documento, data);
  if (situacao === 'nao-se-aplica') return { veredito: 'nao-se-aplica', situacao };
  const falta = !cbs || !ibs;
  if (falta && situacao === 'obrigatorio') return { veredito: 'irregular', situacao };
  if (falta) return { veredito: 'preparar-antes-da-virada', situacao };
  return { veredito: 'regular', situacao };
}
document.getElementById('formulario').addEventListener('submit', (evento) => {
  evento.preventDefault();
  const r = validar(
    document.getElementById('regime').value,
    document.getElementById('documento').value,
    document.getElementById('data').value,
    document.getElementById('cbs').checked,
    document.getElementById('ibs').checked,
  );
  const destino = document.getElementById('resultado');
  destino.replaceChildren();
  const caixa = document.createElement('div');
  caixa.className = `veredito ${r.veredito}`;
  const titulo = document.createElement('h2');
  titulo.textContent = `Veredito: ${r.veredito}`;
  const detalhe = document.createElement('p');
  detalhe.textContent = `Situacao da obrigacao: ${r.situacao}. Confira o fundamento e as fontes na API e no README.`;
  caixa.append(titulo, detalhe);
  destino.append(caixa);
});
