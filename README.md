
# Circuito RC com Arduino

## Introdução

Um circuito RC (Resistor-Capacitor) é um circuito elétrico composto por um resistor e um capacitor. Este tipo de circuito é fundamental no estudo de eletrônica, pois demonstra o comportamento de carga e descarga de um capacitor através de um resistor. O circuito RC tem diversas aplicações práticas, como filtros de frequência, temporizadores e circuitos de acoplamento/desacoplamento.

Neste projeto, utilizamos um Arduino Uno para monitorar e controlar um circuito RC, permitindo-nos observar e medir o processo de carga e descarga do capacitor em tempo real.

## Componentes Utilizados

| Componente | Quantidade | Descrição |
|------------|------------|-----------|
| Arduino Uno | 1 | Microcontrolador para controle e monitoramento |
| Capacitor | 1 | Componente para armazenamento de carga elétrica |
| Resistor | 2 | Componente para limitar a corrente elétrica |
| Interruptor | 1 | Controle manual do circuito |
| Jumpers | Vários | Cabos para conexões elétricas |



## Projetos

### Arduino Uno RC
**Link do drive:** https://drive.google.com/drive/u/0/folders/1EcJl_TilR4Mj9i74HsyCfyTV_m5JkMgQ

![Código Arduino Uno RC](assets/Arduino_Uno_RC.png)

### Simulação no Tinkercad

![Código no Tinkercad](assets/Tinkercad.png)

### Resultado no Gráfico

![Gráfico de Carga e Descarga](assets/grafico.png)

O gráfico acima demonstra o comportamento característico de um circuito RC, onde podemos observar dois processos fundamentais:

1. **Processo de Carga**: A curva ascendente mostra o capacitor sendo carregado, seguindo uma função exponencial. Inicialmente, a taxa de carga é alta e vai diminuindo gradualmente até atingir a tensão máxima do circuito.

2. **Processo de Descarga**: A curva descendente representa a descarga do capacitor, também seguindo um comportamento exponencial. A tensão decresce rapidamente no início e depois mais lentamente, aproximando-se de zero.

## Conclusão

O circuito RC com Arduino demonstra de forma prática conceitos importantes de eletrônica, como constante de tempo RC, carga e descarga de capacitores, e a interação entre componentes passivos. Este projeto serve como uma excelente ferramenta educacional para entender o comportamento de circuitos RC e sua aplicação em sistemas eletrônicos reais. Através do Arduino, podemos visualizar e analisar esses fenômenos de forma interativa e precisa.