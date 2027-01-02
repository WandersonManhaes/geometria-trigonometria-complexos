# Aula 11 – Consequências da semelhança de triângulos

**Conteúdo:** relações métricas no triângulo retângulo, teorema de Pitágoras e sua recíproca, natureza de um triângulo, segmentos incomensuráveis, existência de triângulos e teorema da bissetriz interna.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- demonstrar as relações métricas do triângulo retângulo e o teorema de Pitágoras;
- decidir, pelos lados, se um triângulo é acutângulo, retângulo ou obtusângulo;
- calcular diagonais, alturas, cordas e tangentes;
- demonstrar que o lado e a diagonal de um quadrado são incomensuráveis;
- demonstrar e aplicar o teorema da bissetriz interna.

**De onde partimos.** Na Aula 10, vimos que dois ângulos bastam para garantir a semelhança. Nesta, um único traço, a altura relativa à hipotenusa, produz três triângulos semelhantes. Dessa figura sai o teorema mais conhecido da Geometria.

## 1. Relações métricas no triângulo retângulo

Seja $`ABC`$ retângulo em $`A`$. Use esta notação em toda a aula:

- $`a=BC`$ é a hipotenusa, e $`b=CA`$ e $`c=AB`$ são os catetos;
- $`h=AD`$ é a altura relativa à hipotenusa;
- $`m=BD`$ e $`n=DC`$ são as **projeções** dos catetos $`c`$ e $`b`$ sobre a hipotenusa.

Como $`\hat B`$ e $`\hat C`$ são agudos, $`D`$ está entre $`B`$ e $`C`$, e $`m+n=a`$.

![A altura relativa à hipotenusa forma três triângulos semelhantes](figura-1.png)

### Teorema 1

*Em um triângulo retângulo, com a notação acima,*

```math
b^2=a\,n,\qquad c^2=a\,m,\qquad h^2=m\,n,\qquad a\,h=b\,c .
```

**Demonstração.** Os ângulos agudos de um triângulo retângulo são complementares. Em $`ABD`$, $`B\hat AD=90^\circ-\hat B=\hat C`$. Em $`ACD`$, $`C\hat AD=90^\circ-\hat C=\hat B`$. Por AA, os três triângulos são semelhantes:

```math
ABC\sim DBA\sim DAC .
```

- De $`ABC\sim DBA`$: $`\frac{AB}{DB}=\frac{BC}{BA}`$, ou $`\frac cm=\frac ac`$. Logo, $`c^2=am`$.
- De $`ABC\sim DAC`$: $`\frac{AC}{DC}=\frac{BC}{AC}`$, ou $`\frac bn=\frac ab`$. Logo, $`b^2=an`$.
- De $`DBA\sim DAC`$: $`\frac{DB}{DA}=\frac{DA}{DC}`$, ou $`\frac mh=\frac hn`$. Logo, $`h^2=mn`$.
- De $`ABC\sim DBA`$: $`\frac{AC}{DA}=\frac{BC}{BA}`$, ou $`\frac bh=\frac ac`$. Logo, $`ah=bc`$. $`\blacksquare`$

O número $`\sqrt{mn}`$ é a **média geométrica** de $`m`$ e $`n`$. Assim, cada cateto é a média geométrica entre a hipotenusa e a sua projeção, e a altura, entre as duas projeções.

## 2. O teorema de Pitágoras

### Teorema 2 (Pitágoras)

*Em um triângulo retângulo, o quadrado da hipotenusa é a soma dos quadrados dos catetos:* $`a^2=b^2+c^2`$.

**Demonstração.** Some as duas primeiras relações: $`b^2+c^2=an+am=a(n+m)=a\cdot a`$. $`\blacksquare`$

O teorema também vale ao contrário. E podemos ir além: a comparação entre $`a^2`$ e $`b^2+c^2`$ revela o tipo do ângulo $`\hat A`$, qualquer que seja o triângulo.

### Teorema 3 (natureza do ângulo)

*Em um triângulo $`ABC`$ qualquer, com $`a=BC`$, $`b=CA`$ e $`c=AB`$:*

*(a) $`\hat A`$ é reto se, e somente se, $`a^2=b^2+c^2`$;*

*(b) $`\hat A`$ é agudo se, e somente se, $`a^2<b^2+c^2`$;*

*(c) $`\hat A`$ é obtuso se, e somente se, $`a^2>b^2+c^2`$.*

**Demonstração.** Provemos primeiro as idas. Se $`\hat A`$ é reto, é o teorema de Pitágoras. Senão, seja $`H`$ o pé da perpendicular baixada de $`C`$ à reta $`\overleftrightarrow{AB}`$, e $`x=AH>0`$. Em $`AHC`$, $`CH^2=b^2-x^2`$.

*$`\hat A`$ agudo.* $`H`$ está na semirreta $`\overrightarrow{AB}`$, e $`HB=|c-x|`$. No triângulo $`HBC`$ (ou diretamente, se $`H=B`$),

```math
a^2=CH^2+HB^2=b^2-x^2+(c-x)^2=b^2+c^2-2cx<b^2+c^2 .
```

*$`\hat A`$ obtuso.* $`H`$ está na semirreta oposta, e $`HB=c+x`$. Do mesmo modo, $`a^2=b^2+c^2+2cx>b^2+c^2`$.

Para as voltas, note que as três hipóteses sobre $`\hat A`$ esgotam os casos, e as três conclusões se excluem. Se $`a^2=b^2+c^2`$, por exemplo, $`\hat A`$ não pode ser agudo nem obtuso, pois levaria a uma desigualdade. Logo, é reto. Os outros são iguais. $`\blacksquare`$

O item (a) contém a **recíproca do teorema de Pitágoras**. Para classificar um triângulo, basta testar o **maior** lado, oposto ao maior ângulo.

![O terceiro lado revela o tipo do ângulo](figura-2.png)

## 3. Medidas que vale a pena conhecer

### Proposição 1

*(a) A diagonal de um quadrado de lado $`\ell`$ mede $`\ell\sqrt2`$.*

*(b) A altura de um triângulo equilátero de lado $`\ell`$ mede $`\frac{\ell\sqrt3}2`$.*

*(c) Em um triângulo com ângulos de $`30^\circ`$, $`60^\circ`$ e $`90^\circ`$ e hipotenusa $`\ell`$, os catetos medem $`\frac\ell2`$ e $`\frac{\ell\sqrt3}2`$.*

**Demonstração.** (a) $`d^2=\ell^2+\ell^2`$. (b) A altura é também mediana: $`h^2=\ell^2-\frac{\ell^2}4=\frac{3\ell^2}4`$. (c) O cateto oposto a $`30^\circ`$ é metade da hipotenusa (Corolário 4 da Aula 5), e o outro sai por Pitágoras, como em (b). $`\blacksquare`$

**Cordas e tangentes.** Em um círculo de raio $`r`$:

- uma corda à distância $`d`$ do centro mede $`2\sqrt{r^2-d^2}`$;
- o segmento tangente traçado de um ponto à distância $`d`$ do centro mede $`\sqrt{d^2-r^2}`$.

Nos dois casos, há um triângulo retângulo com o raio. Na corda, o raio é a hipotenusa. Na tangente, é um cateto.

## 4. Segmentos incomensuráveis

Dois segmentos são **comensuráveis** quando há uma unidade que cabe um número inteiro de vezes em cada um, isto é, quando a razão entre eles é um número racional. Na Aula 8, tivemos o cuidado de demonstrar Tales também para o outro caso. Chegou a hora de ver que ele existe.

### Teorema 4

*O lado e a diagonal de um quadrado são incomensuráveis.*

**Demonstração.** Se fossem comensuráveis, teríamos $`\sqrt2=\frac pq`$, com $`p`$ e $`q`$ inteiros positivos. Simplifique a fração até que $`p`$ e $`q`$ não sejam ambos pares. Elevando ao quadrado, $`p^2=2q^2`$, e $`p^2`$ é par. O quadrado de um ímpar é ímpar, e portanto $`p`$ é par: $`p=2k`$. Então $`4k^2=2q^2`$, ou $`q^2=2k^2`$, e $`q`$ também é par. Contradição. $`\blacksquare`$

Não existe régua, por mais fina que seja a graduação, que meça exatamente os dois segmentos. Para os gregos, que esperavam descrever tudo com razões de números inteiros, a descoberta foi um choque.

## 5. Quais triângulos existem?

A desigualdade triangular diz que os lados de um triângulo satisfazem $`|b-c|<a<b+c`$. E o contrário? Se três números satisfazem isso, há um triângulo com esses lados? Deixamos essa pergunta em aberto nas Aulas 4 e 7. Pitágoras a responde.

### Teorema 5

*Se $`a,b,c`$ são positivos e $`|b-c|<a<b+c`$, existe um triângulo de lados $`a`$, $`b`$ e $`c`$.*

**Demonstração.** Tome $`\overline{AB}`$ com $`AB=c`$ e defina os números

```math
x=\frac{b^2+c^2-a^2}{2c},\qquad y=b^2-x^2 .
```

Primeiro, $`y>0`$. De fato, $`y=(b-x)(b+x)`$, e

```math
b-x=\frac{a^2-(b-c)^2}{2c}>0,\qquad b+x=\frac{(b+c)^2-a^2}{2c}>0 .
```

Marque $`H`$ na reta $`\overleftrightarrow{AB}`$ com $`AH=|x|`$: na semirreta $`\overrightarrow{AB}`$ se $`x\ge0`$, e na oposta se $`x<0`$. Em todos os casos, $`HB=|c-x|`$. Levante em $`H`$ a perpendicular à reta, e marque nela $`C`$ com $`HC=\sqrt y`$. Por Pitágoras,

```math
AC^2=x^2+y=b^2,\qquad BC^2=(c-x)^2+y=c^2-2cx+b^2=a^2 .\qquad\blacksquare
```

**Consequência.** Dois círculos de raios $`b`$ e $`c'`$, com centros à distância $`d`$, cortam-se em dois pontos quando $`|b-c'|<d<b+c'`$: o triângulo de lados $`b`$, $`c'`$ e $`d`$ existe, e há um de cada lado da reta dos centros. É a justificativa da tabela da Aula 7 e das construções com compasso.

## 6. O teorema da bissetriz interna

A bissetriz de $`\hat A`$ corta o lado oposto. Em que ponto? No meio, só se $`AB=AC`$. Em geral, o ponto fica mais perto do vértice do lado menor, e a proporção é exata.

### Teorema 6

*Se $`\overline{AD}`$ é bissetriz interna do triângulo $`ABC`$, então*

```math
\frac{BD}{AB}=\frac{DC}{AC} .
```

**Demonstração.** Trace por $`B`$ a paralela a $`\overleftrightarrow{AD}`$, que corta a reta $`\overleftrightarrow{CA}`$ em $`E`$, com $`A`$ entre $`C`$ e $`E`$. Então:

- $`A\hat EB=C\hat AD`$ (correspondentes);
- $`A\hat BE=B\hat AD`$ (alternos internos).

Como $`\overline{AD}`$ é bissetriz, os dois ângulos são congruentes. O triângulo $`ABE`$ é isósceles, e $`AE=AB`$. Por Tales, no triângulo $`CBE`$, $`\frac{BD}{DC}=\frac{EA}{AC}=\frac{AB}{AC}`$, que equivale à igualdade do enunciado. $`\blacksquare`$

![Uma paralela transforma a bissetriz em Tales](figura-3.png)

**Em fórmulas.** Como $`BD+DC=a`$, $`BD=\frac{ac}{b+c}`$ e $`DC=\frac{ab}{b+c}`$.

## 7. Exemplos resolvidos

**Exemplo 1 (relações métricas).** Os catetos de um triângulo retângulo são $`c=6`$ e $`b=8`$. Calcule $`a`$, $`m`$, $`n`$ e $`h`$.

$`a=\sqrt{36+64}=10`$. $`m=\frac{c^2}a=3{,}6`$ e $`n=\frac{b^2}a=6{,}4`$. $`h=\frac{bc}a=4{,}8`$. Confira: $`m+n=10`$ e $`mn=23{,}04=4{,}8^2`$.

**Exemplo 2 (escada).** Uma escada de 2,5 m está apoiada em uma parede vertical, com o pé a 0,7 m da parede. Que altura alcança?

$`\sqrt{6{,}25-0{,}49}=\sqrt{5{,}76}=2{,}4`$ m.

**Exemplo 3 (corda).** Em um círculo de raio 13, uma corda está a 5 do centro. Quanto mede?

$`2\sqrt{169-25}=24`$.

**Exemplo 4 (classificar).** Classifique os triângulos de lados 9, 12, 15; 6, 8, 9; e 4, 5, 7.

- $`15^2=225=81+144`$: retângulo.
- $`9^2=81<36+64=100`$: acutângulo.
- $`7^2=49>16+25=41`$: obtusângulo.

**Exemplo 5 (equilátero).** Calcule a altura, o inraio e o circunraio de um triângulo equilátero de lado 10.

$`h=5\sqrt3`$. Pela Aula 9, $`r=\frac h3=\frac{5\sqrt3}3`$ e $`R=2r=\frac{10\sqrt3}3`$.

**Exemplo 6 (caixa).** Qual é a maior vareta reta que cabe em uma caixa de 3 por 4 por 12?

A diagonal do fundo mede $`\sqrt{9+16}=5`$. Ela forma com a altura um triângulo retângulo, cuja hipotenusa é a diagonal da caixa: $`\sqrt{25+144}=13`$.

**Exemplo 7 (bissetriz).** Em $`ABC`$, $`AB=6`$, $`AC=9`$ e $`BC=10`$. A bissetriz de $`\hat A`$ corta $`\overline{BC}`$ em $`D`$. Calcule $`BD`$ e $`DC`$.

$`\frac{BD}{DC}=\frac69=\frac23`$, e a soma é 10: $`BD=4`$ e $`DC=6`$.

**Exemplo 8 (tangente comum).** Dois círculos de raios 9 e 4 são tangentes exteriormente. Uma reta é tangente aos dois em pontos distintos $`A`$ e $`B`$. Calcule $`AB`$.

Os raios $`\overline{OA}`$ e $`\overline{O'B}`$ são perpendiculares à tangente. Trace por $`O'`$ a paralela a $`\overleftrightarrow{AB}`$, até encontrar $`\overline{OA}`$ em $`F`$. O quadrilátero $`ABO'F`$ é um retângulo, e $`OFO'`$ é retângulo em $`F`$, com $`OO'=13`$ e $`OF=9-4=5`$. Logo, $`AB=FO'=\sqrt{169-25}=12`$.

![A tangente comum e o triângulo retângulo escondido](figura-4.png)

Com raios $`R`$ e $`r`$ quaisquer, $`AB=\sqrt{(R+r)^2-(R-r)^2}=2\sqrt{Rr}`$.

**Exemplo 9 (altura de um prédio).** De um ponto do chão, vê-se o topo de um prédio sob um ângulo de $`45^\circ`$ com a horizontal. Afastando-se mais 30 m, o ângulo passa a $`30^\circ`$. Qual é a altura do prédio?

Seja $`x`$ a altura. No primeiro ponto, o triângulo é retângulo isósceles, e a distância ao prédio é $`x`$. No segundo, os ângulos são $`30^\circ`$, $`60^\circ`$ e $`90^\circ`$, e a distância é $`x\sqrt3`$. Então $`x\sqrt3-x=30`$, e $`x=\frac{30}{\sqrt3-1}=15(\sqrt3+1)\approx41`$ m.

## 8. Erros comuns

- **Usar $`a^2=b^2+c^2`$ sem ângulo reto**, ou com a hipotenusa no lugar errado.
- **Simplificar $`\sqrt{b^2+c^2}`$ para $`b+c`$.** $`\sqrt{9+16}=5`$, e não 7.
- **Trocar as projeções.** $`c^2=am`$ usa a projeção do **próprio** cateto $`c`$.
- **Testar a natureza do triângulo com um lado que não é o maior.** Todo triângulo tem ao menos dois ângulos agudos.
- **Supor que a bissetriz chega ao ponto médio** do lado oposto.
- **Arredondar $`\sqrt2`$ cedo demais** e concluir que uma medida é exata.

## 9. Resumo

- $`b^2=an`$, $`c^2=am`$, $`h^2=mn`$ e $`ah=bc`$.
- $`a^2=b^2+c^2`$ se, e somente se, $`\hat A`$ é reto. Com $`<`$, agudo. Com $`>`$, obtuso.
- Diagonal do quadrado: $`\ell\sqrt2`$. Altura do equilátero: $`\frac{\ell\sqrt3}2`$.
- $`\sqrt2`$ é irracional: há segmentos incomensuráveis.
- $`|b-c|<a<b+c`$ garante a existência do triângulo.
- Bissetriz interna: $`\frac{BD}{AB}=\frac{DC}{AC}`$.

## Questões

**Nível 1: conceitos**

1. Classifique como verdadeira ou falsa e justifique:  
   (a) em todo triângulo, o quadrado do maior lado é a soma dos quadrados dos outros dois;  
   (b) o triângulo de lados 5, 6 e 8 é obtusângulo;  
   (c) a altura relativa à hipotenusa é no máximo metade da hipotenusa;  
   (d) a bissetriz interna divide o lado oposto em segmentos congruentes em todo triângulo;  
   (e) multiplicando por 3 os lados de um triângulo retângulo, obtém-se outro triângulo retângulo.
2. As projeções dos catetos sobre a hipotenusa medem 9 e 16. Calcule a hipotenusa, a altura e os catetos.
3. Classifique quanto aos ângulos os triângulos de lados: (a) 7, 24, 25; (b) 5, 7, 9; (c) 8, 9, 11.
4. As diagonais de um losango medem 10 e 24. Calcule o perímetro.

**Nível 2: aplicação**

5. (a) A diagonal de um quadrado mede 8. Calcule o lado. (b) A altura de um triângulo equilátero mede 6. Calcule o lado.
6. Em $`ABC`$, $`AB=10`$, $`AC=15`$ e $`BC=20`$. Calcule os segmentos em que a bissetriz de $`\hat A`$ divide $`\overline{BC}`$.
7. Dois postes verticais, de 4 m e 9 m, estão a 12 m um do outro em um terreno plano. Calcule a distância entre os topos.
8. Dois círculos têm o mesmo centro e raios 6 e 10. Uma corda do maior é tangente ao menor. Quanto mede?
9. Uma folha quadrada $`ABCD`$ de lado 8 é dobrada de modo que o vértice $`C`$ caia sobre o ponto médio $`M`$ de $`\overline{AB}`$. A dobra corta $`\overline{BC}`$ em $`P`$. Calcule $`BP`$ e $`PM`$.

**Nível 3: demonstração**

10. (**Comprimento da mediana.**) Seja $`M`$ o ponto médio de $`\overline{BC}`$. Prove que $`AB^2+AC^2=2\,AM^2+\frac{BC^2}2`$. *Sugestão:* use o pé $`H`$ da altura de $`A`$ e escreva $`HB`$ e $`HC`$ em função de $`MH`$.
11. (**Bissetriz externa.**) Em $`ABC`$, com $`AB>AC`$, a bissetriz do ângulo externo em $`A`$ corta a reta $`\overleftrightarrow{BC}`$ em $`S`$. Prove que $`\frac{SB}{SC}=\frac{AB}{AC}`$.
12. Sejam $`m`$ e $`n`$ positivos. (a) Descreva como construir, com régua e compasso, um segmento de medida $`\sqrt{mn}`$. (b) Use a figura para provar que $`\sqrt{mn}\le\frac{m+n}2`$ e diga quando há igualdade.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Falsa: só nos triângulos retângulos. (b) Verdadeira: $`64>25+36=61`$. (c) Verdadeira: a altura é a menor distância de $`A`$ à reta $`\overleftrightarrow{BC}`$, e a mediana relativa à hipotenusa mede $`\frac a2`$. (d) Falsa: só quando os outros dois lados são congruentes. (e) Verdadeira: $`(3b)^2+(3c)^2=9(b^2+c^2)=(3a)^2`$.
2. $`a=25`$, $`h=\sqrt{9\cdot16}=12`$, $`c=\sqrt{25\cdot9}=15`$ e $`b=\sqrt{25\cdot16}=20`$.
3. (a) $`625=49+576`$: retângulo. (b) $`81>25+49=74`$: obtusângulo. (c) $`121<64+81=145`$: acutângulo.
4. As diagonais são perpendiculares e se cortam ao meio. O lado é $`\sqrt{5^2+12^2}=13`$, e o perímetro, 52.
5. (a) $`\ell=\frac8{\sqrt2}=4\sqrt2`$. (b) $`\ell=\frac{12}{\sqrt3}=4\sqrt3`$.
6. A razão é $`\frac{10}{15}=\frac23`$: 8, junto a $`B`$, e 12, junto a $`C`$.
7. Traçando uma horizontal pelo topo do menor, os catetos são 12 e $`9-4=5`$: 13 m.
8. O raio do menor até o ponto de tangência é perpendicular à corda: $`2\sqrt{100-36}=16`$.
9. A dobra conserva distâncias: $`PM=PC=8-BP`$. Seja $`x=BP`$. O triângulo $`MBP`$ é retângulo em $`B`$, com $`MB=4`$: $`x^2+16=(8-x)^2`$, ou $`16x=48`$. $`BP=3`$ e $`PM=5`$.
10. Sejam $`d=MH`$ e $`s=\frac{BC}2`$. As distâncias de $`H`$ a $`B`$ e a $`C`$ são $`s+d`$ e $`|s-d|`$, em alguma ordem. Por Pitágoras, $`AB^2+AC^2=2AH^2+(s+d)^2+(s-d)^2=2AH^2+2d^2+2s^2`$. Como $`AH^2+d^2=AM^2`$, a soma é $`2AM^2+2s^2=2AM^2+\frac{BC^2}2`$. Se $`H`$ coincide com $`M`$, $`B`$ ou $`C`$, a conta continua válida, com um dos termos igual a zero.
11. Seja $`X`$ um ponto da reta $`\overleftrightarrow{BA}`$, com $`A`$ entre $`B`$ e $`X`$: $`\overleftrightarrow{AS}`$ é a bissetriz de $`C\hat AX`$. Como $`AB>AC`$, $`C`$ está entre $`B`$ e $`S`$. Trace por $`C`$ a paralela a $`\overleftrightarrow{AS}`$, que corta $`\overline{AB}`$ em $`F`$. Então $`A\hat FC=X\hat AS`$ (correspondentes) e $`A\hat CF=C\hat AS`$ (alternos internos). São congruentes, e $`AF=AC`$. Por Tales, no triângulo $`BSA`$, $`\frac{BS}{CS}=\frac{BA}{FA}=\frac{AB}{AC}`$.
12. (a) Em uma reta, marque $`B`$, $`D`$ e $`C`$, com $`BD=m`$ e $`DC=n`$. Trace um semicírculo de diâmetro $`\overline{BC}`$ e, por $`D`$, a perpendicular a $`\overline{BC}`$, que o corta em $`A`$. O ângulo $`B\hat AC`$ é reto, e $`AD=\sqrt{mn}`$, pelo Teorema 1. (b) O raio é $`\frac{m+n}2`$. Se $`O`$ é o centro, $`AD\le AO`$, pois $`\overline{AD}`$ é perpendicular à reta. Há igualdade quando $`D=O`$, isto é, $`m=n`$.

</details>

## No computador

[`aula11.py`](aula11.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 10](../aula-10-semelhanca-triangulos) | [Início](../README.md) | [Aula 12](../aula-12-area)
