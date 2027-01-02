# Aula 12 – Introdução ao conceito de área

**Conteúdo:** ideia e propriedades da área, áreas do retângulo, triângulo, paralelogramo, trapézio e losango, razões entre áreas, área de figuras semelhantes, fórmula de Heron, inraio, circunraio e Pitágoras por áreas.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- enunciar as propriedades que definem a área;
- demonstrar e usar as fórmulas das principais figuras;
- comparar áreas sem calculá-las, pelas bases e pelas alturas;
- usar o quadrado da razão de semelhança;
- calcular a área de um triângulo pelos três lados, com o inraio e o circunraio.

**O problema.** Qual de dois terrenos é maior, se um é comprido e estreito e o outro é quase quadrado? Os perímetros não respondem: um retângulo de 1 por 9 e outro de 5 por 5 têm o mesmo perímetro, mas no segundo cabe muito mais. É preciso medir **quanto do plano** a figura ocupa.

## 1. O que é área

Medir um segmento é compará-lo com uma unidade. Com a área, é igual: a unidade é um quadrado de lado 1. Se o lado mede 1 cm, a unidade é o centímetro quadrado (1 cm²).

Admitimos que a cada polígono corresponde um número, a sua **área**, com estas propriedades:

- **A1.** A área é um número positivo.
- **A2.** Polígonos congruentes têm a mesma área.
- **A3.** Se um polígono é dividido em dois, que só têm em comum pontos da borda, a sua área é a soma das áreas das partes.
- **A4.** O quadrado de lado 1 tem área 1.

Indicamos por $`[ABC]`$ a área do triângulo $`ABC`$, por $`[ABCD]`$ a do quadrilátero $`ABCD`$, e assim por diante.

De A1 e A3 segue um fato que usaremos muito: se um polígono está contido em outro, a área dele não é maior. De A3, por repetição, a soma vale para qualquer número de partes.

**O que não se afirma.** Figuras de mesma área **não** precisam ser congruentes. A área mede o tamanho e ignora a forma.

## 2. O retângulo

### Teorema 1

*A área de um retângulo de lados $`b`$ e $`h`$ é $`b\,h`$.*

**Demonstração.** *Quadradinhos.* Divida os lados do quadrado unitário em $`n`$ partes iguais. As paralelas aos lados formam $`n^2`$ quadrados congruentes. Por A2, A3 e A4, cada quadrado de lado $`\frac1n`$ tem área $`\frac1{n^2}`$.

*Cerco.* Tome $`n`$ grande, e sejam $`p`$ e $`q`$ o número de segmentos de medida $`\frac1n`$ que cabem inteiros em $`b`$ e em $`h`$:

```math
\frac pn\le b<\frac{p+1}n,\qquad\frac qn\le h<\frac{q+1}n .
```

Dentro do retângulo cabem $`pq`$ quadradinhos, e $`(p+1)(q+1)`$ deles o cobrem. Logo, a área $`S`$ satisfaz

```math
\frac{pq}{n^2}\le S\le\frac{(p+1)(q+1)}{n^2} .
```

Multiplicando as desigualdades de $`b`$ e $`h`$, vê-se que o número $`bh`$ está **entre os mesmos extremos**. A distância entre $`S`$ e $`bh`$ não passa, portanto, da diferença entre eles:

```math
|S-bh|\le\frac{p+q+1}{n^2}\le\frac{b+h+1}n .
```

Isso vale para todo $`n`$ grande, e o lado direito pode ser tão pequeno quanto se queira. Logo, $`S-bh=0`$. $`\blacksquare`$

![O retângulo entre os quadradinhos de dentro e os que o cobrem](figura-1.png)

Se $`b`$ e $`h`$ são inteiros, basta contar quadrados. O trabalho da demonstração é com medidas como $`\sqrt2`$, em que nenhuma malha se encaixa. É o mesmo cuidado que tivemos com o teorema de Tales.

## 3. Triângulos e quadriláteros

### Teorema 2

*A área de um triângulo é metade do produto de um lado pela altura relativa a ele.*

**Demonstração.** *Triângulo retângulo.* A diagonal divide um retângulo em dois triângulos congruentes. Logo, um triângulo retângulo de catetos $`b`$ e $`c`$ tem área $`\frac{bc}2`$.

*Caso geral.* Sejam $`a=BC`$, $`D`$ o pé da altura de $`A`$ e $`h=AD`$.

- Se $`D`$ está entre $`B`$ e $`C`$, $`[ABC]=[ABD]+[ADC]=\frac{BD\cdot h}2+\frac{DC\cdot h}2=\frac{a\,h}2`$.
- Se $`D`$ está fora, com $`B`$ entre $`D`$ e $`C`$, por exemplo, $`[ABC]=[ADC]-[ADB]=\frac{(DC-DB)\,h}2=\frac{a\,h}2`$.
- Se $`D`$ coincide com $`B`$ ou $`C`$, o triângulo é retângulo. $`\blacksquare`$

Qualquer lado pode ser a base. Os três produtos são iguais, e isso serve para **calcular alturas** (Exemplo 2).

### Teorema 3

*(a) A área de um paralelogramo é o produto de um lado pela distância entre ele e o lado oposto.*

*(b) A área de um trapézio de bases $`B`$ e $`b`$ e altura $`h`$ é $`\frac{(B+b)\,h}2`$.*

*(c) Se as diagonais de um quadrilátero convexo são perpendiculares e medem $`d`$ e $`d'`$, a área é $`\frac{d\,d'}2`$. Em particular, isso vale para o losango.*

**Demonstração.** (b) Uma diagonal divide o trapézio em dois triângulos. Um tem base $`B`$, o outro tem base $`b`$, e os dois têm altura $`h`$, pois retas paralelas são equidistantes (Aula 6). A soma é $`\frac{Bh}2+\frac{bh}2`$.

(a) A mesma divisão vale no paralelogramo, com $`B=b`$: a área é $`\frac{(b+b)h}2=bh`$.

(c) Seja $`O`$ o encontro de $`\overline{AC}`$ e $`\overline{BD}`$. Com base $`\overline{BD}`$, as alturas de $`ABD`$ e $`CBD`$ são $`AO`$ e $`OC`$. A soma é $`\frac{BD\,(AO+OC)}2=\frac{BD\cdot AC}2`$. $`\blacksquare`$

**Observação.** $`\frac{B+b}2`$ é a base média do trapézio (Aula 8). A área é o produto da base média pela altura.

## 4. Comparar áreas

Muitas vezes, a razão entre duas áreas é mais útil que as próprias áreas.

### Proposição 1

*(a) Se dois triângulos têm a mesma altura, a razão entre as áreas é a razão entre as bases.*

*(b) Se dois triângulos têm a mesma base $`\overline{BC}`$ e os terceiros vértices estão em uma reta paralela a $`\overline{BC}`$, as áreas são iguais.*

*(c) Se $`D`$ está em $`\overline{AB}`$ e $`E`$ está em $`\overline{AC}`$, com $`D`$ e $`E`$ diferentes de $`A`$, então $`\dfrac{[ADE]}{[ABC]}=\dfrac{AD}{AB}\cdot\dfrac{AE}{AC}`$.*

**Demonstração.** (a) O fator $`\frac h2`$ se cancela. (b) As alturas são iguais, porque a distância entre paralelas é constante. (c) Os triângulos $`ADE`$ e $`ABE`$ têm a mesma altura, baixada de $`E`$, e $`\frac{[ADE]}{[ABE]}=\frac{AD}{AB}`$. Já $`ABE`$ e $`ABC`$ têm a mesma altura, baixada de $`B`$, e $`\frac{[ABE]}{[ABC]}=\frac{AE}{AC}`$. Multiplique. (Se $`D=B`$ ou $`E=C`$, uma das razões é 1.) $`\blacksquare`$

![O vértice desliza em uma paralela à base, e a área não muda](figura-2.png)

**Uma consequência:** a mediana divide o triângulo em dois de **mesma área**, pois as bases são iguais e a altura é comum.

### Teorema 4

*Se dois triângulos são semelhantes, com razão $`k`$, a razão entre as áreas é $`k^2`$. O mesmo vale para polígonos semelhantes.*

**Demonstração.** A base fica multiplicada por $`k`$, e a altura também (Proposição 2 da Aula 10). O produto fica multiplicado por $`k^2`$. Um polígono convexo se divide, pelas diagonais de um vértice, em triângulos. Nos polígonos semelhantes, os triângulos correspondentes são semelhantes na razão $`k`$, e todas as parcelas são multiplicadas por $`k^2`$. $`\blacksquare`$

![Com lados 3 vezes maiores, cabem 9 triângulos](figura-3.png)

É a promessa da Aula 10. Um exemplo: ampliar uma foto de 10 cm de largura para 15 cm multiplica os lados por $`1{,}5`$, mas o papel gasto, por $`2{,}25`$.

## 5. A área pelos três lados

Os três lados determinam o triângulo (LLL). Deve haver, portanto, uma fórmula só com eles.

### Teorema 5 (fórmula de Heron)

*Um triângulo de lados $`a`$, $`b`$, $`c`$ e semiperímetro $`p=\frac{a+b+c}2`$ tem área*

```math
S=\sqrt{p\,(p-a)(p-b)(p-c)} .
```

**Demonstração.** Na prova do Teorema 5 da Aula 11, a altura $`h`$ relativa ao lado $`c`$ satisfaz

```math
h^2=\frac{\left(a^2-(b-c)^2\right)\left((b+c)^2-a^2\right)}{4c^2} .
```

Como $`S=\frac{c\,h}2`$, $`S^2=\frac{c^2h^2}4`$. Fatore as diferenças de quadrados:

```math
S^2=\frac{(a-b+c)(a+b-c)(b+c-a)(b+c+a)}{16} .
```

Agora, $`a+b+c=2p`$, $`b+c-a=2(p-a)`$, $`a-b+c=2(p-b)`$ e $`a+b-c=2(p-c)`$. Os quatro fatores 2 cancelam o 16. $`\blacksquare`$

### Teorema 6

*Sejam $`r`$ o inraio e $`R`$ o circunraio do triângulo. Então*

```math
S=p\,r\qquad\text{e}\qquad S=\frac{a\,b\,c}{4R} .
```

**Demonstração.** O incentro $`I`$ está dentro do triângulo, à distância $`r`$ dos três lados (Aula 9). Ligando $`I`$ aos vértices, $`S=\frac{ar}2+\frac{br}2+\frac{cr}2=pr`$.

Para a outra, seja $`h`$ a altura relativa ao lado $`a`$. Na Questão 11 da Aula 10, vimos que $`bc=2R\,h`$. Logo, $`S=\frac{a\,h}2=\frac{a}2\cdot\frac{bc}{2R}`$. $`\blacksquare`$

## 6. Pitágoras, agora por áreas

Na Aula 11, Pitágoras veio da semelhança. Com áreas, há uma prova que quase dispensa palavras.

Tome um triângulo retângulo de catetos $`b`$ e $`c`$ e hipotenusa $`a`$. Em um quadrado de lado $`b+c`$, encaixe quatro cópias dele, uma em cada canto.

![Quatro triângulos e um quadrado inclinado](figura-4.png)

O quadrilátero que sobra tem os quatro lados iguais a $`a`$. Seus ângulos são retos: em cada vértice, ele completa $`180^\circ`$ com dois ângulos agudos complementares. É, portanto, um quadrado de lado $`a`$. Comparando as áreas,

```math
(b+c)^2=4\cdot\frac{bc}2+a^2\quad\Longrightarrow\quad b^2+2bc+c^2=2bc+a^2\quad\Longrightarrow\quad a^2=b^2+c^2 .
```

O enunciado ganha um novo sentido: o quadrado construído sobre a hipotenusa tem a mesma **área** que os outros dois juntos.

## 7. Exemplos resolvidos

**Exemplo 1 (piso).** Uma sala de 3,5 m por 4,2 m será coberta com peças quadradas de 35 cm de lado. Quantas são necessárias?

As áreas são $`14{,}7`$ m² e $`0{,}35^2=0{,}1225`$ m²: $`\frac{14{,}7}{0{,}1225}=120`$ peças. Como $`350=10\cdot35`$ e $`420=12\cdot35`$, elas se encaixam sem cortes. Se não se encaixassem, a divisão das áreas daria só um mínimo.

**Exemplo 2 (três lados).** Um triângulo tem lados 13, 14 e 15. Calcule a área, a altura relativa ao lado 14, o inraio e o circunraio.

$`p=21`$ e $`S=\sqrt{21\cdot8\cdot7\cdot6}=\sqrt{7056}=84`$.

A altura sai de $`84=\frac{14\,h}2`$: $`h=12`$. Pelo Teorema 6, $`r=\frac{84}{21}=4`$ e $`R=\frac{13\cdot14\cdot15}{4\cdot84}=\frac{65}8`$.

**Exemplo 3 (equilátero).** Calcule a área de um triângulo equilátero de lado $`\ell`$.

A altura é $`\frac{\ell\sqrt3}2`$ (Aula 11): $`S=\frac{\ell^2\sqrt3}4`$.

**Exemplo 4 (trapézio isósceles).** As bases medem 5 e 11, e os lados não paralelos, 5. Calcule a área.

Baixando as alturas pelos vértices da base menor, sobram dois segmentos de $`\frac{11-5}2=3`$. A altura é $`\sqrt{25-9}=4`$, e a área, $`\frac{(11+5)\cdot4}2=32`$.

**Exemplo 5 (altura por dois caminhos).** Um triângulo retângulo tem catetos 5 e 12. Calcule a altura relativa à hipotenusa.

A hipotenusa é 13. A área é $`\frac{5\cdot12}2=30`$, e também $`\frac{13\,h}2`$. Logo, $`h=\frac{60}{13}`$. É a relação $`ah=bc`$ da Aula 11, vista como igualdade de áreas.

**Exemplo 6 (só razões).** Em um triângulo $`ABC`$ de área 60, $`D`$ está em $`\overline{BC}`$, com $`BD=2\,DC`$, e $`E`$ é o ponto médio de $`\overline{AD}`$. Calcule $`[ABE]`$.

$`[ABD]=\frac23\cdot60=40`$. Em $`ABD`$, $`\overline{BE}`$ é mediana, e $`[ABE]=20`$. Não precisamos de nenhum lado nem de nenhuma altura.

**Exemplo 7 (corte paralelo).** Uma paralela a $`\overline{BC}`$ corta $`\overline{AB}`$ em $`D`$ e $`\overline{AC}`$ em $`E`$, com $`AD=4`$ e $`DB=6`$. A área de $`ABC`$ é 75. Calcule as áreas de $`ADE`$ e do trapézio $`DBCE`$.

$`ADE\sim ABC`$, com razão $`\frac4{10}=\frac25`$. Logo, $`[ADE]=\frac4{25}\cdot75=12`$, e o trapézio tem $`75-12=63`$. Cuidado: a razão é $`\frac{AD}{AB}`$, e não $`\frac{AD}{DB}`$.

**Exemplo 8 (bissetriz interna, outra vez).** Prove por áreas que, se $`\overline{AD}`$ é bissetriz interna, $`\frac{BD}{DC}=\frac{AB}{AC}`$.

Calcule $`\frac{[ABD]}{[ADC]}`$ de dois modos. Com as bases em $`\overline{BC}`$, a altura é a mesma, e a razão é $`\frac{BD}{DC}`$. Com as bases $`\overline{AB}`$ e $`\overline{AC}`$, as alturas baixadas de $`D`$ são iguais, pois $`D`$ equidista dos lados do ângulo (Aula 9), e a razão é $`\frac{AB}{AC}`$.

**Exemplo 9 (um terreno).** Um terreno $`ABCD`$ tem $`AB=7`$, $`BC=15`$, $`CD=13`$ e $`DA=21`$, em decâmetros, e é dividido pela diagonal $`AC=20`$. Calcule a área.

- $`ABC`$: $`p=21`$ e $`S=\sqrt{21\cdot14\cdot6\cdot1}=42`$.
- $`ACD`$: $`p=27`$ e $`S=\sqrt{27\cdot7\cdot14\cdot6}=126`$.

Total: 168 dam², ou 16 800 m². Medir a diagonal foi **indispensável**: os quatro lados não determinam um quadrilátero, que pode ser deformado como uma armação articulada.

## 8. Erros comuns

- **Confundir área com perímetro.** Um pode crescer enquanto o outro diminui.
- **Usar um lado no lugar da altura.** No paralelogramo, a área não é o produto dos dois lados, a não ser que seja retângulo.
- **Dobrar os lados e dobrar a área.** Ela fica multiplicada por 4.
- **Converter unidades como se fossem de comprimento.** 1 m² $`=10\,000`$ cm², e não 100 cm².
- **Esquecer de dividir por 2** no triângulo, no trapézio e no losango.
- **Usar o perímetro em vez do semiperímetro** na fórmula de Heron.

## 9. Resumo

- Retângulo: $`bh`$. Paralelogramo: $`bh`$. Triângulo: $`\frac{bh}2`$. Trapézio: $`\frac{(B+b)h}2`$. Losango: $`\frac{dd'}2`$.
- Mesma altura: as áreas estão entre si como as bases.
- Semelhança de razão $`k`$: áreas na razão $`k^2`$.
- Heron: $`S=\sqrt{p(p-a)(p-b)(p-c)}`$.
- $`S=pr=\frac{abc}{4R}`$.

## Questões

**Nível 1: conceitos**

1. Classifique como verdadeira ou falsa e justifique:  
   (a) dois triângulos de mesma área são congruentes;  
   (b) dois retângulos de mesmo perímetro têm a mesma área;  
   (c) se os lados de um triângulo dobram, a área dobra;  
   (d) a mediana divide o triângulo em dois de mesma área;  
   (e) a razão entre os perímetros de dois triângulos semelhantes é a raiz quadrada da razão entre as áreas.
2. Calcule a área de: (a) um triângulo de base 14 e altura 9; (b) um trapézio de bases 6 e 10 e altura 7; (c) um losango de lado 10 com uma diagonal de 12.
3. A base de um retângulo aumenta 10%, e a altura diminui 10%. O que acontece com a área?
4. Quantos centímetros quadrados há em 2,5 m²? E quantos hectares há em 45 000 m²? (1 hectare é a área de um quadrado de 100 m de lado.)

**Nível 2: aplicação**

5. Um triângulo tem lados 7, 8 e 9. Calcule a área, a menor altura, o inraio e o circunraio.
6. Em um triângulo retângulo de catetos 6 e 12, inscreve-se um quadrado com um vértice no ângulo reto, dois lados sobre os catetos e o vértice oposto na hipotenusa. Calcule o lado do quadrado **por áreas**.
7. Um paralelogramo $`ABCD`$ tem área 48. $`M`$ é o ponto médio de $`\overline{CD}`$, e $`\overline{AM}`$ corta a diagonal $`\overline{BD}`$ em $`E`$. Calcule as áreas de $`ABD`$, $`ADE`$, $`DEM`$ e $`BCME`$.
8. As bases de um trapézio medem 4 e 10, e a área é 98. As diagonais o dividem em quatro triângulos. Calcule as quatro áreas.
9. Em uma planta na escala 1:50, um apartamento ocupa 240 cm². Qual é a área real, em metros quadrados?

**Nível 3: demonstração**

10. Prove que as três medianas dividem o triângulo em seis triângulos de mesma área.
11. (Teorema de Viviani.) Prove que a soma das distâncias de um ponto interior de um triângulo equilátero aos três lados não depende do ponto. Quanto vale?
12. Fixados um lado $`a`$ e o perímetro $`2p`$, prove que o triângulo de maior área é o isósceles com $`b=c`$. *Sugestão:* use Heron e a Questão 12 da Aula 11.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Falsa: base 4 e altura 3, ou base 6 e altura 2. (b) Falsa: $`1\times9`$ e $`5\times5`$. (c) Falsa: fica multiplicada por 4. (d) Verdadeira: bases iguais e altura comum. (e) Verdadeira: $`k=\sqrt{k^2}`$.
2. (a) 63. (b) $`\frac{16\cdot7}2=56`$. (c) A metade da outra diagonal é $`\sqrt{100-36}=8`$, e a área, $`\frac{12\cdot16}2=96`$.
3. Fica multiplicada por $`1{,}1\cdot0{,}9=0{,}99`$: diminui 1%.
4. 25 000 cm². Um hectare tem 10 000 m²: 4,5 hectares.
5. $`p=12`$ e $`S=\sqrt{12\cdot5\cdot4\cdot3}=\sqrt{720}=12\sqrt5`$. A menor altura é relativa ao maior lado: $`\frac{24\sqrt5}9=\frac{8\sqrt5}3`$. $`r=\frac{12\sqrt5}{12}=\sqrt5`$. $`R=\frac{504}{48\sqrt5}=\frac{21\sqrt5}{10}`$.
6. Ligue o vértice do quadrado que está na hipotenusa ao vértice do ângulo reto. O triângulo fica dividido em dois, com bases 6 e 12 (os catetos) e a mesma altura $`x`$, o lado do quadrado. $`\frac{6x}2+\frac{12x}2=36`$, e $`x=4`$.
7. $`[ABD]=24`$. Como $`\overline{DM}`$ é paralelo a $`\overline{AB}`$ e mede a metade, $`ABE\sim MDE`$, com razão 2: $`BE=2\,DE`$ e $`AE=2\,EM`$. Logo, $`[ADE]=\frac13\cdot24=8`$ e $`[DEM]=\frac12\cdot8=4`$. Por fim, $`[BCME]=[BCD]-[DEM]=24-4=20`$.
8. A altura é $`\frac{2\cdot98}{14}=14`$. Os triângulos apoiados nas bases são semelhantes, com razão $`\frac4{10}`$, e as alturas, que somam 14, são 4 e 10. As áreas são $`\frac{4\cdot4}2=8`$ e $`\frac{10\cdot10}2=50`$. Cada triângulo lateral, somado ao de área 8, tem base 4 e altura 14, isto é, área 28: são 20 e 20. Confere: $`8+50+20+20=98`$.
9. A razão é 50, e a das áreas, 2500: $`240\cdot2500=600\,000`$ cm² $`=60`$ m².
10. Sejam $`M`$, $`N`$ e $`P`$ os pontos médios de $`\overline{BC}`$, $`\overline{CA}`$ e $`\overline{AB}`$, e $`G`$ o baricentro. Em $`GBC`$, $`\overline{GM}`$ é mediana, e $`[GBM]=[GMC]=x`$. Do mesmo modo, $`[GCN]=[GNA]=y`$ e $`[GAP]=[GPB]=z`$. Como $`\overline{AM}`$ é mediana de $`ABC`$, $`[ABM]=[ACM]`$: $`x+2z=x+2y`$, e $`y=z`$. Com $`\overline{BN}`$, $`x=y`$, pelo mesmo motivo.
11. Seja $`\ell`$ o lado, $`h`$ a altura do triângulo e $`x,y,z`$ as distâncias. Ligue o ponto aos vértices: $`\frac{\ell x}2+\frac{\ell y}2+\frac{\ell z}2=\frac{\ell h}2`$. Logo, $`x+y+z=h`$.
12. $`S^2=p(p-a)\cdot(p-b)(p-c)`$, e $`p(p-a)`$ é fixo. Os números $`p-b`$ e $`p-c`$ são positivos e têm soma $`2p-b-c=a`$, também fixa. Pela desigualdade entre as médias, $`(p-b)(p-c)\le\left(\frac a2\right)^2`$, com igualdade exatamente quando $`p-b=p-c`$, isto é, $`b=c`$. Esse triângulo existe, pois $`2b=2p-a>a`$.

</details>

## No computador

[`aula12.py`](aula12.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 11](../aula-11-consequencias-semelhanca) | [Início](../README.md)
