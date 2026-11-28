// Regras da "Visão do diretor" (funções puras, sem tela)
//
// - Competência: o mês escolhido no filtro "Período"; no "Ano todo", o último mês em que
//   pelo menos 70% das unidades já prestaram contas (mesma regra da Visão geral).
// - Nunca soma valores de unidades diferentes: só conta unidades ou mostra o valor de cada uma.
// - As sugestões de ação são regras simples e precisam ser validadas com as gerências.
import { CONFIG } from '../config';
import { analisarItensUnidade, contagemPorMes, valor } from './analise';

/** Limites das regras (ajuste aqui depois de validar com as gerências). */
export const REGRAS = {
  pioraMinima: 0.2,     // déficit pelo menos 20% maior que no mês anterior
  margemRisco: 0.03,    // superávit menor que 3% das receitas
  mesesQueda: 2,        // resultado caindo há 2 meses seguidos
};

const enviou = (u, m) => Boolean(u.v[m] && (u.v[m].DESP || u.v[m].REC));
const res = (u, m) => valor(u, m, 'RES');

/** Mês de referência da página. */
export function competenciaReferencia(unidades, mesesAno, periodo) {
  if (periodo && periodo !== 'acum') return periodo;
  if (!mesesAno.length) return null;
  const cont = contagemPorMes(unidades, mesesAno);
  const max = Math.max(...cont.map((c) => c.enviaram));
  const completos = cont.filter((c) => c.enviaram > 0 && c.enviaram >= 0.7 * max);
  return (completos[completos.length - 1] || cont[cont.length - 1]).m;
}

/** Meses seguidos no vermelho, contando para trás a partir de m. */
function mesesSeguidos(u, ate) {
  let n = 0;
  for (let i = ate.length - 1; i >= 0; i--) {
    const m = ate[i];
    if (!enviou(u, m) || res(u, m) >= 0) break;
    n++;
  }
  return n;
}

/** Situação de cada unidade na competência, com o motivo e a sugestão de ação. */
export function avaliarUnidades(unidades, mesesAno, m) {
  const ate = mesesAno.filter((x) => x <= m);
  const ant = ate.length > 1 ? ate[ate.length - 2] : null;
  return unidades.filter((u) => enviou(u, m)).map((u) => {
    const r = res(u, m);
    const rec = valor(u, m, 'REC');
    const deficit = r < 0;
    const seguidos = mesesSeguidos(u, ate);
    const temAnt = ant && enviou(u, ant);
    const rAnt = temAnt ? res(u, ant) : null;
    const piora = deficit && temAnt && rAnt < 0 ? r / rAnt - 1 : null;
    const entrou = deficit && temAnt && rAnt >= 0;
    const margem = rec > 0 ? r / rec : null;

    // risco: superávit apertado e resultado caindo nos últimos meses
    const ult = ate.slice(-(REGRAS.mesesQueda + 1));
    const caindo = ult.length === REGRAS.mesesQueda + 1 && ult.every((x) => enviou(u, x))
      && ult.every((x, i) => i === 0 || res(u, x) < res(u, ult[i - 1]));
    const risco = !deficit && margem !== null && margem < REGRAS.margemRisco && caindo;

    let nivel = -1, motivo = '', acao = '', tom = '';
    if (deficit && seguidos >= CONFIG.alertaMeses) {
      nivel = 3; tom = 'neg'; motivo = `Déficit há ${seguidos} meses seguidos`; acao = 'Solicitar plano de ação à OSS';
    } else if (piora !== null && piora >= REGRAS.pioraMinima) {
      nivel = 2; tom = 'neg'; motivo = `Déficit ${Math.round(piora * 100)}% maior que no mês anterior`; acao = 'Analisar as despesas por item';
    } else if (entrou) {
      nivel = 2; tom = 'neg'; motivo = 'Saiu do superávit para o déficit'; acao = 'Acompanhar no próximo mês';
    } else if (deficit) {
      nivel = 1; tom = 'neg'; motivo = 'Em déficit no mês'; acao = 'Acompanhar no próximo mês';
    } else if (risco) {
      nivel = 0; tom = 'alerta'; motivo = `Risco: margem de ${(margem * 100).toLocaleString('pt-BR', { maximumFractionDigits: 1 })}%`;
      acao = `Monitorar: resultado caindo há ${REGRAS.mesesQueda} meses`;
    }
    return { u, res: r, deficit, seguidos, piora, entrou, margem, risco, nivel, motivo, acao, tom };
  });
}

/** Lista "Unidades que pedem ação", da mais grave para a menos grave. */
export const pedemAcao = (avaliadas) => avaliadas
  .filter((a) => a.nivel >= 0)
  .sort((a, b) => b.nivel - a.nivel || b.seguidos - a.seguidos || a.res - b.res);

/**
 * Projeção do fim do ano, unidade por unidade (sem somar unidades):
 * acumulado até a competência + média mensal × meses que faltam.
 * Dois cenários: média do ano e média dos últimos 3 meses → faixa de unidades em déficit.
 */
export function projecaoAno(unidades, mesesAno, m) {
  const ate = mesesAno.filter((x) => x <= m);
  const faltam = 12 - Number(m.slice(5, 7));
  let hoje = 0, cenA = 0, cenB = 0, base = 0;
  unidades.forEach((u) => {
    const ms = ate.filter((x) => enviou(u, x));
    if (!ms.length) return;
    base++;
    const vals = ms.map((x) => res(u, x));
    const acum = vals.reduce((s, v) => s + v, 0);
    const mediaAno = acum / vals.length;
    const ult3 = vals.slice(-3);
    const media3 = ult3.reduce((s, v) => s + v, 0) / ult3.length;
    if (acum < 0) hoje++;
    if (acum + mediaAno * faltam < 0) cenA++;
    if (acum + media3 * faltam < 0) cenB++;
  });
  return { base, hoje, faltam, min: Math.min(cenA, cenB), max: Math.max(cenA, cenB) };
}

/** Mapa do ano: unidades em déficit por mês (meses do ano inteiro; os que não têm dado ficam vazios). */
export function mapaAno(unidades, ano, mesesModelo, m) {
  const todos = Array.from({ length: 12 }, (_, i) => `${ano}-${String(i + 1).padStart(2, '0')}`);
  const comDado = todos.filter((x) => mesesModelo.includes(x) && x <= m);
  const cont = Object.fromEntries(contagemPorMes(unidades, comDado).map((c) => [c.m, c]));
  const algumMes = unidades.filter((u) => comDado.some((x) => enviou(u, x) && res(u, x) < 0)).length;
  return {
    meses: todos.map((x) => ({ m: x, c: cont[x] || null })),
    algumMes,
  };
}

/** O item de despesa que mais subiu em cada unidade (último mês × média dos anteriores). */
export function oQuePuxou(modelo, avaliadas, mesesAno, m, quantas = 3) {
  const janela = mesesAno.filter((x) => x <= m);
  return avaliadas.filter((a) => a.deficit).slice(0, 8)
    .map((a) => {
      const alta = analisarItensUnidade(modelo, a.u, [m], janela).destaques.maiorAlta;
      return alta && alta.mesUltimo === m ? { a, alta } : null;
    })
    .filter(Boolean)
    .slice(0, quantas);
}
