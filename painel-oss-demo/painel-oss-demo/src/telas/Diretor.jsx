// Visão do diretor: o que precisa de atenção na competência, em uma tela.
// Só conta unidades ou mostra o valor de cada uma — nunca soma unidades diferentes.
import { useMemo } from 'react';
import { usePainel } from '../contexto/PainelContexto';
import { CONFIG } from '../config';
import { link } from '../hooks/useRota';
import { contagemPorMes } from '../utils/analise';
import { avaliarUnidades, competenciaReferencia, mapaAno, oQuePuxou, pedemAcao, projecaoAno } from '../utils/diretor';
import { mesLongo, nomeItemCurto, reais } from '../utils/despesas';
import { nomeCurto, plural } from '../utils/formatacao';
import Icone from '../components/comum/Icone';
import '../styles/diretor.css';

const MES_CURTO = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez'];

export default function Diretor() {
  const { modelo, unidades, mesesAno, filtro } = usePainel();
  const m = useMemo(() => competenciaReferencia(unidades, mesesAno, filtro.periodo), [unidades, mesesAno, filtro.periodo]);

  const dados = useMemo(() => {
    if (!m) return null;
    const ate = mesesAno.filter((x) => x <= m);
    const ant = ate.length > 1 ? ate[ate.length - 2] : null;
    const ativas = unidades.filter((u) => ate.some((x) => u.v[x]));
    const [cAtual, cAnt] = [contagemPorMes(ativas, [m])[0], ant ? contagemPorMes(ativas, [ant])[0] : null];
    const avaliadas = avaliarUnidades(unidades, mesesAno, m);
    const lista = pedemAcao(avaliadas);
    return {
      ant, ativas, cAtual, cAnt, lista,
      seguidos: avaliadas.filter((a) => a.deficit && a.seguidos >= CONFIG.alertaMeses).length,
      risco: avaliadas.filter((a) => a.risco).length,
      proj: projecaoAno(unidades, mesesAno, m),
      mapa: mapaAno(ativas, filtro.ano, modelo.meses, m),
      puxou: oQuePuxou(modelo, lista, mesesAno, m),
    };
  }, [modelo, unidades, mesesAno, m, filtro.ano]);

  if (!dados) return <div className="vazio-pagina">Ainda não há prestações de contas neste ano.</div>;

  const { ant, ativas, cAtual, cAnt, lista, seguidos, risco, proj, mapa, puxou } = dados;
  const mes = mesLongo(m);
  const mesAnt = ant ? mesLongo(ant) : null;
  const def = cAtual.vermelho, env = cAtual.enviaram;
  const delta = cAnt ? def - cAnt.vermelho : null;
  const faltam = ativas.length - env;
  const comparacao = delta === null ? '' : delta === 0 ? `, o mesmo número de ${mesAnt}` : `, ${Math.abs(delta)} a ${delta > 0 ? 'mais' : 'menos'} que em ${mesAnt}`;

  return (
    <div className="dir">
      <section className="dir-resumo" aria-labelledby="dir-resumo">
        <h1 id="dir-resumo">Resumo de {mes}{filtro.periodo === 'acum' && <span className="dir-nota"> · último mês com a maioria das contas enviadas</span>}</h1>
        <p className="dir-frase">
          <b className="neg">{def} de {env}</b> unidades fecharam {mes} em déficit{comparacao}.
          {seguidos > 0 && <> <b className="neg">{plural(seguidos, 'está', 'estão')}</b> no vermelho há {CONFIG.alertaMeses} meses ou mais.</>}
          {proj.faltam > 0 && <> No ritmo atual, <b>entre {proj.min} e {proj.max}</b> devem fechar o ano com déficit acumulado.</>}
        </p>
      </section>

      <section className="dir-numeros" aria-label="Números do mês">
        <a className="dir-num" href={link('unidades', { f: 'deficit' })}>
          <span>Unidades em déficit</span>
          <b className="neg">{def}<small> / {env}</small></b>
          {delta !== null && <em className={delta > 0 ? 'neg' : delta < 0 ? 'pos' : ''}>{delta > 0 ? '▲' : delta < 0 ? '▼' : '='} {Math.abs(delta)} vs. {mesAnt}</em>}
        </a>
        <a className="dir-num" href={link('unidades', { f: 'alerta' })}>
          <span>Déficit há {CONFIG.alertaMeses}+ meses seguidos</span>
          <b className={seguidos ? 'neg' : ''}>{seguidos}</b>
          <em>{seguidos === 1 ? 'unidade' : 'unidades'}</em>
        </a>
        <div className="dir-num">
          <span>Risco de déficit no próximo mês</span>
          <b className={risco ? 'texto-alerta' : ''}>{risco}</b>
          <em>superávit apertado e caindo</em>
        </div>
        <a className="dir-num" href={link('entregas')}>
          <span>Contas de {mes} ainda não enviadas</span>
          <b>{faltam}</b>
          <em>de {ativas.length} unidades</em>
        </a>
      </section>

      <div className="dir-colunas">
        <section className="card dir-acao" aria-labelledby="dir-acao">
          <div className="dir-topo">
            <h2 id="dir-acao">Unidades que pedem ação</h2>
            <span className="muted">Da mais grave para a menos grave</span>
          </div>
          {lista.length ? (
            <ul className="dir-lista">
              {lista.slice(0, 8).map((a) => (
                <li key={a.u.aba}>
                  <a href={link('unidade', a.u.aba)}>
                    <span className="dir-unidade">
                      <b>{nomeCurto(a.u.nome)}</b>
                      <span className={`pill ${a.tom === 'neg' ? 'pill-neg' : 'pill-cmp-acima'}`}>{a.motivo}</span>
                    </span>
                    <span className="dir-sugestao"><small>Sugestão</small>{a.acao}</span>
                    <span className={`dir-valor ${a.res < 0 ? 'neg' : ''}`}>{reais(a.res)}</span>
                  </a>
                </li>
              ))}
            </ul>
          ) : <p className="vazio">Nenhuma unidade em déficit ou em risco em {mes}.</p>}
          {lista.length > 8 && (
            <a className="dir-rodape-link" href={link('unidades', { f: 'deficit' })}>Ver todas as unidades em déficit <Icone nome="seta" tamanho={16} /></a>
          )}
        </section>

        <aside className="dir-lateral" aria-label="Tendências">
          <section className="card" aria-labelledby="dir-ano">
            <h2 id="dir-ano">Projeção do ano</h2>
            {proj.faltam > 0 ? (
              <>
                <p className="dir-lateral-sub">Unidades que devem fechar {filtro.ano} com déficit acumulado</p>
                <p className="dir-grande">entre {proj.min} e {proj.max}<small> de {proj.base}</small></p>
                <p className="dir-lateral-sub">Hoje: {plural(proj.hoje, 'unidade', 'unidades')} com déficit acumulado até {mes}.</p>
              </>
            ) : (
              <p className="dir-grande">{proj.hoje}<small> de {proj.base} fecharam o ano com déficit acumulado</small></p>
            )}
            <div className="dir-mapa-bloco">
              <span className="dir-lateral-sub">Unidades em déficit por mês</span>
              <div className="dir-mapa">
                {mapa.meses.map(({ m: x, c }) => {
                  const p = c && c.enviaram ? c.vermelho / c.enviaram : null;
                  const nivel = p === null ? 'vazio' : p >= 0.5 ? 'forte' : p >= 0.35 ? 'medio' : 'leve';
                  return (
                    <div key={x} className="dir-mes" title={c ? `${MES_CURTO[+x.slice(5, 7) - 1]}: ${c.vermelho} de ${c.enviaram} em déficit` : 'Sem dados'}>
                      <span className={`dir-celula ${nivel} ${x === m ? 'atual' : ''}`}>{c ? c.vermelho : '—'}</span>
                      <small>{MES_CURTO[+x.slice(5, 7) - 1]}</small>
                    </div>
                  );
                })}
              </div>
              <div className="dir-legenda">
                <span><i className="leve" /> menos de 35%</span>
                <span><i className="medio" /> 35% a 49%</span>
                <span><i className="forte" /> metade ou mais</span>
              </div>
              <span className="dir-lateral-sub">{mapa.algumMes} de {ativas.length} unidades tiveram déficit em pelo menos 1 mês.</span>
            </div>
          </section>

          {puxou.length > 0 && (
            <section className="card" aria-labelledby="dir-puxou">
              <h2 id="dir-puxou">O que puxou o déficit</h2>
              <p className="dir-lateral-sub">Despesa que mais subiu em {mes}, comparada à média dos meses anteriores</p>
              <ul className="dir-puxou">
                {puxou.map(({ a, alta }) => (
                  <li key={a.u.aba}>
                    <a href={link('unidade', a.u.aba)}>
                      <span><b>{nomeCurto(a.u.nome)}</b><small>{nomeItemCurto(alta.item)}</small></span>
                      <span className="neg">+{reais(alta.dif)}{alta.mediaAnt > 0 && <small>+{Math.round((alta.dif / alta.mediaAnt) * 100)}%</small>}</span>
                    </a>
                  </li>
                ))}
              </ul>
              <a className="dir-rodape-link" href={link('itens')}>Abrir Despesas por item <Icone nome="seta" tamanho={16} /></a>
            </section>
          )}
        </aside>
      </div>

      <p className="dir-nota-rodape">
        Projeção: acumulado de cada unidade + a média mensal dela (do ano e dos últimos 3 meses) nos meses que faltam. É estimativa, não valor oficial.
        As sugestões de ação são regras automáticas, a validar com as gerências.
      </p>
    </div>
  );
}
