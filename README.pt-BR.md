[English](README.md) · [Português](README.pt-BR.md)

![Arthur Moreira · Network Engineering | Systems Administration · Data Centers | Cybersecurity | Cloud Computing](assets/banner.svg)

# Arthur Moreira

**Estudante do técnico em Redes de Computadores no SENAI · Desenvolvimento full stack na Space — Technology & Innovation**

Sou Arthur Moreira da Silva. Meu interesse em engenharia de redes começa na camada física. No SENAI, reconstruí o cabeamento entre bancadas e rack de um laboratório e trabalhei com equipamentos Cisco, Windows Server e Azure. Quero levar essa experiência para operações de rede, data centers e administração de sistemas.

[LinkedIn](https://www.linkedin.com/in/arthur-moreira-99abb43b9) · [GitHub](https://github.com/darthackerarth)

## Projetos em destaque

### SENAI · Reconstrução da rede do laboratório

**Projeto acadêmico concluído.** O desafio era permitir que cada conexão de bancada pudesse ser rastreada até o rack de acesso. Instalei keystones nas áreas de trabalho, organizei o cabeamento horizontal, etiquetei os pontos e organizei o rack. A identificação nas duas pontas permite que o próximo técnico acompanhe o caminho físico durante o diagnóstico.

![Percurso conceitual do ponto na bancada ao rack de acesso pelo cabeamento horizontal](assets/cabling.pt-BR.svg)

<details>
<summary>Outros quatro cases acadêmicos · serviços, nuvem e troubleshooting</summary>

- **Windows Server · identidade e arquivos.** Usei AD DS para identidade, compartilhamentos SMB e permissões NTFS para acesso, FSRM para cotas e IIS para hospedagem. As permissões do compartilhamento e do sistema de arquivos importam no diagnóstico de acesso.
- **Azure · integração de aplicação.** Uma solução acadêmica reuniu VNet e sub-redes, VM Windows, App Service, Azure SQL Database, Functions e Blob Storage. O projeto integrou computação, hospedagem, dados estruturados e armazenamento de objetos.
- **Servidor web · implantação.** Implantei e administrei um servidor web em laboratório. Essa prática conectou a administração do sistema operacional à disponibilidade de um serviço para seus usuários.
- **Cisco Catalyst 8200 · troubleshooting.** Trabalhei na recuperação autorizada do acesso administrativo pelo console. O caso envolveu distinguir o acesso à administração do equipamento da conectividade de rede.

</details>

## Competências técnicas

<p>
<img src="assets/stack-network.svg" alt="Cisco" height="28"/>
<img src="assets/stack-systems.svg" alt="Windows Server" height="28"/>
<img src="assets/stack-cloud.svg" alt="Azure" height="28"/>
<img src="assets/stack-code.svg" alt="Python / Bash" height="28"/>
</p>

**Prática** reúne atividades acadêmicas e profissionais. **Formação** identifica conteúdos estudados no SENAI. **Design** indica tecnologias escolhidas para laboratórios futuros.

<details>
<summary>🔵 Redes e data centers</summary>

**Engenharia de redes.** Prática com cabeamento estruturado, administração de equipamentos e troubleshooting Cisco por console. A formação cobre TCP/IP, OSI, IPv4 e subnetting, Ethernet, Cisco IOS, roteamento e switching. O NetLab leva essa base ao design em Packet Tracer com VLANs, trunks, roteamento inter-VLAN, DHCP, DNS, NAT e ACLs. O planejamento de cobertura sem fio e topologias faz parte do NetVision.

**Data centers.** Minha experiência com infraestrutura física inclui pontos de bancada, keystones, identificação e organização do rack de acesso. Na formação, estudei patch panels e virtualização. Nos próximos laboratórios, quero investigar disponibilidade, redundância e como um NOC distingue uma indisponibilidade do serviço de uma falha no monitoramento.

</details>
<details>
<summary>🟢 Administração de sistemas e cibersegurança</summary>

**Sistemas.** Prática com Windows Server, IIS, AD DS, FSRM e SMB/NTFS. A formação cobre Linux e Windows, serviços DNS/DHCP, políticas de grupo, usuários, grupos e máquinas virtuais. O roadmap amplia essa base com unidades organizacionais, RDP, permissões Linux, SSH e administração com PowerShell.

**Segurança.** Tenho interesse em pesquisa autorizada de segurança de aplicações e APIs, controle de acesso e defesa. Meus designs de laboratório priorizam privilégio mínimo, hardening, logs sintéticos de endpoints e trilhas de auditoria. O Wireshark é uma ferramenta de estudo para relacionar tráfego de rede e comportamento de serviços.

</details>
<details>
<summary>🟣 Nuvem, automação de infraestrutura e software</summary>

**Nuvem.** O projeto Azure permitiu comparar IaaS em uma VM, serviços gerenciados de aplicação e banco de dados e execução serverless com Functions. Redes em nuvem conectam essas escolhas a uma sub-rede e a um limite de acesso.

**Automação e desenvolvimento.** Na Space, atuo com desenvolvimento full stack e projetos tecnológicos. Python e Bash aparecem no meu trabalho público, e Git e GitHub apoiam a documentação versionada. Meus designs de automação acrescentam PowerShell e Ansible para inventários administrados, provisionamento e verificação. Arduino/C++ faz parte da formação em IoT.

</details>

## Roadmap de engenharia

**🔷 Fase de design · 14 projetos.** Cada design tem uma arquitetura proposta e um cenário de aceitação. O NetLab começa com uma pergunta concreta: após a queda de um uplink, quais conexões devem continuar funcionando?

<details>
<summary>Explorar os designs por área de engenharia</summary>

- **Redes** · [NetLab](designs/enterprise-network-infrastructure/README.pt-BR.md) · [Multi-Branch WAN](designs/secure-multi-branch-network/README.pt-BR.md) · [NetVision](designs/netvision/README.pt-BR.md)
- **Data centers** · [Virtual Data Center](designs/virtual-data-center-lab/README.pt-BR.md) · [Monitoring Center](designs/data-center-monitoring-center/README.pt-BR.md) · [openDCIM Dashboard](designs/opendcim-dashboard/README.pt-BR.md)
- **Sistemas** · [Enterprise Systems](designs/enterprise-systems-administration/README.pt-BR.md) · [Disaster Recovery](designs/disaster-recovery-backup-lab/README.pt-BR.md)
- **Segurança** · [Mini SOC](designs/mini-soc-home-lab/README.pt-BR.md) · [Secure Linux](designs/secure-linux-server/README.pt-BR.md) · [DomainLab](designs/active-directory-security-lab/README.pt-BR.md)
- **Nuvem** · [Private Cloud](designs/private-cloud-infrastructure/README.pt-BR.md)
- **Automação e software** · [Infrastructure Automation](designs/infrastructure-automation/README.pt-BR.md) · [NetWatch](designs/netwatch/README.pt-BR.md)

O NetWatch é uma ferramenta Python proposta para um inventário administrado. O Monitoring Center é um laboratório de integração de Zabbix, Prometheus e Grafana.

</details>

## Formação e desenvolvimento profissional

**SENAI · Técnico em Redes de Computadores, em andamento.** Estudo para a certificação CCNA e aprofundo meus conhecimentos em redes corporativas e de data centers, administração Linux e Windows, segurança de redes, arquitetura de nuvem e automação de infraestrutura.

<details>
<summary>Conteúdos do curso e idiomas</summary>

- **Arquitetura de redes e IoT** · Fundamentos de redes, elétrica introdutória, Arduino e C++.
- **Sistemas operacionais** · Linux, Windows, administração e virtualização.
- **Requisitos e lógica de programação** · Levantamento de requisitos, documentação técnica, planejamento de soluções e algoritmos.
- **Nuvem e serviços corporativos** · Redes, computação, aplicações e armazenamento no Azure, identidade Windows, endereçamento, hospedagem e políticas de arquivos.
- **Redes e cabeamento** · Switching e roteamento Cisco, Ethernet, endereçamento e troubleshooting, cabeamento horizontal, áreas de trabalho, patch panels e racks de acesso.

**Idiomas** · Português nativo · Inglês C2 · Francês intermediário · Alemão e russo básicos.

</details>

![Terminal ilustrativo com áreas de interesse profissional](assets/terminal.svg)

## Atividade no GitHub

![Quatro commits nas branches padrão de três repositórios públicos. Dois em 2 de outubro e dois em 4 de outubro de 2026, UTC.](assets/activity.svg)

Retrato dos repositórios públicos em 7 de dezembro de 2026. As barras contam commits por data UTC do committer nas branches padrão dos meus três repositórios públicos. O calendário nativo do GitHub inclui outros tipos de contribuição. [Histórico de contribuições](https://github.com/darthackerarth#js-contribution-activity)

<details>
<summary>Linguagens dos repositórios · classificação do GitHub</summary>

![Python em dois repositórios públicos, um sem linguagem principal classificada](assets/languages.svg)

O GitHub classificou dois repositórios como Python e deixou o repositório de perfil sem linguagem principal. Cada repositório conta uma vez. [Histórico do repositório de perfil](https://github.com/darthackerarth/darthackerarth/commits/main/)

</details>

## Contato

[LinkedIn](https://www.linkedin.com/in/arthur-moreira-99abb43b9) · [GitHub](https://github.com/darthackerarth)
