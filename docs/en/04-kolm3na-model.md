---
title: "4. The Kolm3na model"
description: "4. The Kolm3na model — Más Carbono, Menos Silicio (Notebook One), Freddy V. Grey."
---

# CHAPTER 4: THE KOLM3NA MODEL

!!! tip "Kolm3na Atlas of Cyber Complexity"
    Country-level KCRCI index on an interactive globe (NCSI, ITU GCI 2024, CISA KEV and Cloudflare): [open the Kolm3na Atlas](https://fgreyv.github.io/kolm3na-atlas/) (Spanish interface). A separate project of the 0rnitorrinco Labs informal lab.

## Cyber-resilient capacities

The Kolm3na model has 7 phases, and for each I will suggest specific controls based on the standards mentioned (ISO 27001/27002, ISO 27005, ISO 22301, NIST CSF, CIS 20 Critical Security Controls, Secure Controls Framework - SCF), aligned with its agnostic, asset-based, multi-normative, and progressive approach. The controls are selected to reflect the objectives of each phase and to advance in maturity.

![Graphical representation of the Kolm3na model (2025)](assets/img/fig-028-p305.png){ loading=lazy }

<p class="caption" markdown>Graphical representation of the Kolm3na model (2025)</p>

### Soul of the Kolm3na model, building and maturing cyber resilience

The Kolm3na model is conceived as a systemic-systemic-systemic model that interconnects the personal (individuals), organizational (processes, structures), and state (regulatory frameworks, global environment) dimensions, with a central purpose of building and maturing cyber resilience. This resilience implies not only surviving the threats of the cybersecurity environment, but thriving in the face of them, transforming uncertainty into a strategic advantage.

The model identifies four essential capacities for achieving this purpose: robustening, adaptability, conservation, and antifragility. These capacities, inspired by physical systems (criticality, modularity, redundancy, degeneracy) and biological systems (structural resistance, adaptive evolution, homeostasis) and by the complexity sciences, are developed and worked through the seven phases and their associated controls. In addition, antifragility, according to the definition of Nassim Nicholas Taleb (2012), is incorporated as the capacity to benefit from uncertainty, “black swans” (unpredictable high-impact events), and chaos, strengthening the organization beyond mere resistance or recovery. We will now proceed to describe each of the cyber-resilient capacities.

### Robustening

Capacity to resist external perturbations without collapsing, strengthening the internal structures (technological, human) in order to withstand initial impacts (example: basic attacks such as phishing or malware). It is based on robust physical systems (example: materials that resist tension).

Robustening is the capacity to make systems, processes, and people stronger and more resistant in the face of known and predictable threats. In cybersecurity, this means building defenses that withstand basic attacks without collapsing, such as a server with up-to-date patches that resists a common malware or a strong password that stops a brute-force attempt. It is the “initial armor” that reduces the probability that an attack will succeed. Foundations:

- Inspired by Nassim Nicholas Taleb (2012): In his book Antifragile, Taleb describes robustening as the resistance to known shocks, a prior step to improving with chaos.
- Relation to ISO 27001 and CIS Controls: Basic controls such as patches (CIS Control 4) or authentication (ISO 27001 A.9.4.2) are practical examples.
- In Kolm3na: It is the base that is built in the first phases in order to withstand initial risks.

A large part of current practices and controls in cybersecurity are focused on obtaining robustness; the generation of structure or the formalization of structures, such as functions, roles, and policies, aims to confer robustness. It must be considered that robustness confers rigidity in a systemic understanding (Kauffman, 1993; Yaneer Bar-Yam, 2004); this means that overly bureaucratic companies are more robust but on the other hand lose flexibility. Examples of this are companies in the public sector or companies that began as part of a public institution and were later privatized, where the levels of bureaucracy diminish the capacity to respond in the face of new situations or emergencies.

### Adaptability

Capacity to dynamically adjust internal responses in the face of changes in the environment, allowing flexibility and evolution (example: adjusting controls in the face of new T1110 tactics). Inspired by biological plasticity (example: evolutionary adaptation).

Adaptability is the capacity to rapidly adjust defenses in the face of changes in threats or the environment. In cybersecurity, this means responding to new tactics (example: a more sophisticated phishing) or unexpected incidents (example: failure of a critical server) with dynamic measures, such as reconfiguring a firewall or isolating a compromised network. It is the “flexibility” that maintains security in the face of the unpredictable. Foundations:

- Inspired by Carlos Gershenson (2007): In complex systems, adaptability arises from constant adjustments based on feedback (example: detect and block).
- Relation to NIST CSF PR.IP-9: Plans that are updated after incidents.
- In Kolm3na: It grows with each phase by adding response options.

### Conservation

Capacity to maintain essential functions and critical structures in the face of perturbations, ensuring operational continuity (example: protecting key data during an attack). It reflects biological homeostasis (example: the body’s internal regulation).

Conservation is the capacity to keep essential functions —such as critical operations or key data— functioning even during an attack. In cybersecurity, this means that a bank continues to process payments even though a server is compromised, thanks to backups or redundancy. It is the “vital core” that ensures continuity. Foundations:

- Inspired by Varela, Maturana y Dávila (1992, 2011): Conserving the essential (example: operations) makes it possible to survive change. Every system is transformed as a function of what is conserved.
- Relation to ISO 27001 - ISO 22301: Critical Assets, Business Continuity (BIA, RTO).
- In Kolm3na: The constant of conservation is integrated, representing how much of what is critical is protected in each phase.

Conservation is the base of the model and is integrated into the model as a constant. As we have indicated, the identification of what is most valuable, what is critical, the crown jewels, is a basic or fundamental practice for building cybersecurity. What the model does is make this conservation explicit; for example, in practice in many organizations we have identified the lack of relevance given to conservation, and other practices are preferred over the identification of what is most critical. The model addresses this point from the understanding of the business, from understanding that what is relevant is to identify the value chain, the related processes, the assets that live in those processes, the related technology, and the information flows.

### Antifragility

Antifragility is that capacity to improve and strengthen itself in the face of stress, uncertainty, and black swans, benefiting from chaos (example: learning from a T1547, T1033, T1190 attack in order to prevent future ones). According to Taleb, it goes beyond resilience, thriving in unpredictable environments. For the purposes of this model and on the basis of what is indicated by Gershenson, antifragility forms part of resilience.

Complex adaptive systems (CAS) move between robustness and adaptation, between rigidity and flexibility, and the equilibrium between these is known as criticality. On the other hand, working the antifragile capacity requires that the organization provide the spaces for accidents to be produced. That is, the organization must manage so that incidents occur.

Antifragility is the capacity not only to resist or recover, but to improve after an attack. In cybersecurity, this means learning from an incident (example: a detected phishing trains employees) in order to prevent other similar ones, like a muscle that grows with exercise. It is the “superpower” that makes the organization stronger with each challenge. Foundations:

- Inspired by Taleb (2012): Antifragile systems thrive in chaos.
- Relation to NIST CSF RS.AN-1: Post-incident analysis generates improvements.
- In Kolm3na: Fa and Lr measure learning and growth.

## The Kolm3na model – description and phases

The Kolm3na model is an exhaustive and multidimensional theoretical-practical framework designed to build and mature cyber resilience in organizations faced with a cybersecurity environment characterized by its high complexity, uncertainty, and dynamism. Inspired by the structure of a beehive, where each cell contributes to the collective well-being through coordinated interactions, Kolm3na reflects a systemic approach that transcends isolated technical solutions in order to integrate three interdependent dimensions:

- Personal Dimension: The capacities, knowledge, and behaviors of the individuals within the organization (employees, administrators, leaders).
- Organizational Dimension: The operational processes, technological structures, internal policies, and management dynamics that sustain the entity.
- State Dimension: The regulatory context (example: GDPR, ISO 27001), local and international regulations, and the global trends that frame operations.

The central purpose of the model is to transform the organization into a complex adaptive system capable not only of resisting the perturbations of the cybersecurity environment, but of evolving and thriving in the face of them, reaching an optimal state of maturity according to the Capability Maturity Model Integration (CMMI), from a level 1 (reactive, anticipation 10%) to a level 5 (optimized, anticipation 95%). This cybersecurity environment is characterized by an external variety (V<sub>environment</sub>) estimated at ≈10<sup>7</sup> possible states, the result of multiple factors:

- Diversity of threats: Known attacks (phishing, malware) and emerging ones (ransomware, APTs).
- Speed of evolution: New tactics (example: T1566 - Phishing, MITRE ATT&CK) arise in days or weeks.
- Global interconnection: Distributed networks, the cloud (AWS, Azure), and IoT devices amplify the attack surface.
- Inherent uncertainty: Unpredictable events such as zero-day attacks or “black swans” (Taleb, 2012).

In contrast, a typical organization starts with a limited internal variety (V<sub>org</sub>), approximately 10<sup>3</sup> states, which generates a significant asymmetry that favors the environment and subjects the organization to a reactive and vulnerable position. Kolm3na addresses this gap by means of a process structured in seven progressive phases, each designed to increment V<sub>org</sub> exponentially until it equals or exceeds V<sub>environment</sub>, achieving a resilience that transcends mere resistance in order to become a strategic advantage.

### Systemic and multidimensional foundation

Kolm3na adopts a holistic, and hologrammatic, approach that considers the organization as a complex adaptive system, not autopoietic, following the distinctions of Maturana y Varela (1992). In autopoiesis, proper to biological systems that are closed at the molecular level (example: cells), the result of the process is the same process (self-production, such as metabolism). However, in organizations —open systems— the result (example: a product, service, or decision) is not the process that generates it, but a consequence of dynamic interactions with the environment. For this reason, Kolm3na emphasizes the conservation of structural dynamics (purpose, values, operability) as the basis for transformation, a key principle of the cultural biology of Maturana y Dávila (2011). These conserved dynamics guide change, ensuring that the organization evolves without losing its functional identity.

### Interdisciplinary theoretical framework

Kolm3na integrates contributions from multiple authors in order to address cybersecurity complexity:

- W. Ross Ashby (1956): The Law of Requisite Variety postulates that internal variety (V<sub>org</sub>) must be equal to or greater than external variety (V<sub>environment</sub>) for effective control. In cybersecurity, this means increasing V<sub>org</sub> from 10<sup>3</sup> to 10<sup>7</sup> by means of controls and capacities (Ashby, 1956).
- Nassim Nicholas Taleb (2012): Antifragility transforms uncertainty into an opportunity, allowing the organization not only to resist, but to thrive in the face of unpredictable events such as advanced attacks (Taleb, 2012).
- Carlos Gershenson (2007): From the complexity sciences, self-organization and emergence enhance robustness and adaptation through dynamic interactions, quantified by entropy (H) and learning rates (Lr) (Gershenson, 2007).
- Dave Snowden (2007): The Cynefin framework classifies threats into the Simple (clear rules), Complicated (expert analysis), Complex (experimental emergence), and Chaotic (immediate action) domains, guiding differentiated strategies for each phase (Snowden & Boone, 2007).
- Otto Scharmer (2007): Theory U proposes a transformational process in five movements (co-initiating, co-sensing, presencing, co-creating, co-evolving), leading from the emerging future in order to co-create collective resilience (Scharmer, 2007).
- Francisco Varela, Humberto Maturana y Ximena Dávila (1992, 2011): The biology of cognition and cultural biology underscore that organizations, as complex adaptive systems, are not autopoietic (molecularly closed), but open, where the conservation of structural dynamics (purpose, culture) is more relevant than change itself. What is conserved guides the transformation, as opposed to focusing only on what changes (Maturana & Varela, 1992; Dávila & Maturana, 2011).

### Structure in seven progressive phases

The model is developed in seven phases, each with specific objectives, detailed controls, and a progressive increment of V<sub>org</sub>:

- Phase 1: Understanding the Business: V<sub>org</sub> ≈ 10<sup>4</sup>, CMMI 1, initial robustening.
- Phase 2: Dynamic Risk Analysis: V<sub>org</sub> ≈ 10<sup>5</sup>, CMMI 2, robustening and adaptability.
- Phase 3: Definition of the Control Environment and Governance Structure: V<sub>org</sub> ≈ 5x10<sup>5</sup>, CMMI 3, structural conservation.
- Phase 4: Implementation of Hygienic Controls: V<sub>org</sub> ≈ 10<sup>6</sup>, CMMI 3, practical robustening.
- Phase 5: Implementation of Baseline-Intermediate Controls:  V<sub>org</sub> ≈ 5×10<sup>6</sup>, CMMI 4, adaptability and conservation.
- Phase 6: Implementation of Advanced Cyber-Resilient Controls: V<sub>org</sub> ≈ 8×10<sup>6</sup>, CMMI 5, technical antifragility.
- Phase 7: Transforming the Cybersecurity Culture: V<sub>org</sub> ≥ 10<sup>7</sup>, CMMI 5, cultural antifragility.

## Phase 1 - Understanding the Business

### Specific Objective

Identify the critical assets and the organizational purpose, reaching a minimum coverage of 90% of the essential elements that sustain the operation and the mission of the organization. This includes hardware (servers, workstations), software (CRM, databases), sensitive data (customers, financial), and the purpose that defines the organizational identity (example: “to guarantee continuity and trust”).

### Contribution to Cyber Resilience

This phase establishes the initial base of cyber resilience by providing a structured and detailed understanding of the organizational system, making it possible to resist basic impacts such as unauthorized accesses or simple malware (initial anticipation 10%, operational availability &gt; 90% under basic threats). It reaches a CMMI 1 (reactive) maturity level, laying the foundations for the subsequent phases by defining what must be conserved and robustened in the face of an environment of limited but present variety. In addition, it provides a more precise assessment of cyber resilience by means of a resilience index (R<sub>index</sub>) based on requisite variety.

### Theoretical Contributions

- W. Ross Ashby (Law of Requisite Variety): Ashby (1956) postulates that internal variety (V<sub>org</sub>) must be sufficient to control the initial external perturbations (V<sub>environment</sub>). In this phase, the identification of assets and purpose initiates V<sub>org</sub> with a minimum variety necessary to manage basic risks (example: unauthorized accesses), passing from a chaotic state (≈ 10<sup>3</sup>) to a structured base (≈ 10<sup>4</sup>).
- Nassim Nicholas Taleb (Antifragility): Taleb (2012) describes robustening as the capacity to resist known shocks without collapsing. Here, identifying critical assets robustens the organization in the face of predictable events (example: basic phishing), preparing the ground for future antifragile challenges.
- Carlos Gershenson (Complexity Sciences): Gershenson (2007) highlights that self-organization arises from the interactions among components. The detailed identification of assets and their relations with the environment (measured by mutual information I<sub>m</sub>) generates an emergent structure that robustens V<sub>org</sub>, initiating a complex adaptive system.
- Dave Snowden (Cynefin - Simple): Snowden y Boone (2007) classify this stage in the Simple domain, where cause-effect relations are clear and predictable (example: “if we identify servers, we can protect them”). The “Sense-Categorize-Respond” approach guides the initial categorization of assets, establishing basic rules for resilience.
- Otto Scharmer (Theory U - Co-initiating): Scharmer (2007) proposes co-initiating as the first movement for aligning the key actors (employees, IT, management) under a common purpose. Suspending prior judgments and building a shared vision robustens the organizational base, initiating the transformational process in U.
- Francisco Varela, Humberto Maturana y Ximena Dávila (Biology of Cognition and Cultural Biology): Maturana y Varela (1992) clarify that autopoiesis, as self-production where the process produces the same process (example: cellular metabolism), is exclusive to biological systems that are closed at the molecular level. Organizations, as open complex adaptive systems, are not autopoietic, since their products (example: banking services) are not the process that generates them. Dávila y Maturana (2011) emphasize that in these systems what is conserved (example: organizational purpose, operational continuity) is more relevant than what changes, guiding the adaptive transformation. This phase conserves purpose as a key structural dynamic, defining what the organization must protect in order to evolve.

### Associated Controls

Identify the value chain, the organizational purpose, key risks, and maturity level, from a systemic perspective. Suggested controls:

- Inspired by ISO 27001 A.5.1.1 - Information security policies: Establish an initial policy that aligns security with the business objectives, based on the value chain.
- Inspired by NIST CSF ID.AM-1 - Inventory of physical assets: Identify critical devices and systems (hardware) that support the key processes.
- Inspired by CIS Control 1 - Inventory and Control of Hardware Assets: Create an initial inventory of devices in order to understand the infrastructure that sustains the value chain.
- Inspired by ISO 22301 4.1 - Understanding of the organization and its context: Analyze the internal/external context (regulations, financial, operational, and technological risks) in order to define the purpose and what is conserved. The understanding that is sought is to understand the common project that the organization has, the organizational purpose.
- Inspired by SCF 101 - Establishment of the scope of the security program: Delimit the critical processes and assets that will be protected, based on systemic interviews.

Description: These controls ensure that the critical assets and processes (value chain) are mapped and that the organizational purpose is understood from a complex adaptive approach, laying the foundations for assessing risks and maturity.

## Phase 2 - Dynamic Risk Analysis

### Specific Objective

Quantify the inherent and residual risks associated with the critical assets identified in Phase 1, reaching a minimum coverage of 90% of the identified risks and a number of unique risks (Nu) greater than 25. This analysis evaluates threats (example: phishing T1566, brute force T1110 according to MITRE ATT&CK), vulnerabilities (example: A01:2021 - Broken Access Control of the OWASP Top 10), financial impacts and probabilities, integrating the Monte Carlo method in order to model the non-linearity, uncertainty, and dynamic dependencies in the determination of risk and cyber resilience. The objective is to generate a dynamic risk profile based on probabilistic simulations that prioritizes efforts, adapts responses, and reflects the real complexity of the cybersecurity environment.

### Contribution to Cyber Resilience

Phase 2 raises the risk-detection rate from 10% (Phase 1) to 50% and reduces the recovery time objective (RTO) to less than 12 hours for basic incidents, reaching a CMMI 2 (structured) level. With Monte Carlo, robustening and adaptability are enhanced by modeling non-linear risks and extreme scenarios. In addition, it provides a more precise assessment of cyber resilience by means of a resilience index (R<sub>index</sub>) based on requisite variety.

### Theoretical Contributions

- W. Ross Ashby (Law of Requisite Variety): Ashby (1956) requires that V<sub>org</sub> ≥ V<sub>environment</sub> for effective control. Monte Carlo expands V<sub>org</sub> to 10<sup>5</sup> by means of simulations, robustening perception in the face of threats such as T1110.
- Nassim Nicholas Taleb (Antifragility): Taleb (2012) highlights preparation for black swans. Monte Carlo models rare events, strengthening the base for future antifragility.
- Carlos Gershenson (Complexity Sciences): Gershenson (2007) uses entropy (H) for uncertainty. Monte Carlo calculates H<sub>sim</sub> from distributions, capturing emergent non-linearity.
- Dave Snowden (Cynefin - Complicated): Snowden y Boone (2007) classify this phase as Complicated, requiring expert analysis. Monte Carlo enriches this analysis with probabilistic simulations.
- Otto Scharmer (Theory U - Co-sensing): Scharmer (2007) advocates capturing emerging patterns. Monte Carlo simulates these dynamics, adapting collective perception.
- Francisco Varela, Humberto Maturana y Ximena Dávila (Biology of Cognition and Cultural Biology): Maturana y Varela (1992) differentiate complex adaptive systems from autopoiesis. Dávila y Maturana (2011) highlight conservation (example: operational understanding) as a guide of the transformation. Monte Carlo conserves this dynamic by modeling non-linear risks without altering the essential structure.

### Inclusion of the Monte Carlo method

The Monte Carlo method (Metropolis & Ulam, 1949) uses random sampling to model systems with uncertainty and non-linearity. Foundation: It generates N<sub>sim</sub>=10,000 iterations based on probability distributions for P (probability) and I (impact).

### Associated Controls

Identify and quantify inherent and residual risks in information security and cyber resilience. Suggested controls:

- Inspired by ISO 27005 8.2 - Risk identification: Identify threats, vulnerabilities, and critical assets, using a structured approach.
- Inspired by NIST CSF ID.RA-1 - Identification of asset risks: Catalog vulnerabilities and threats associated with the assets identified in Phase 1.
- Inspired by CIS Control 4 - Continuous Vulnerability Assessment and Remediation: Scan systems in order to quantify technical vulnerabilities.
- Inspired by ISO 27001 A.12.6.1 - Management of technical vulnerabilities: Assess and prioritize vulnerabilities as a function of their impact on critical assets.
- Inspired by SCF 401 - Quantitative risk analysis: Quantify probability and impact (inherent risk) and adjust with the maturity of the control (residual risk).

Description: These controls make it possible to calculate inherent risk (asset value × vulnerability × threat) and residual risk (incorporating the effectiveness of existing controls), guiding the prioritization of measures in subsequent phases.

## Phase 3 - Definition of the Control Environment and Governance Structure

### Specific Objective

Design and establish a structured control environment and a governance structure that serve as the base for the management of the risks identified in Phase 2, reaching a minimum number of 10 defined KPIs with a normative and operational alignment greater than 95%. This environment includes the definition of policies, roles, responsibilities, metrics, and monitoring processes aligned with international standards (example: ISO 27001:2013, NIST CSF, CIS Controls), ensuring the conservation of the organization’s essential dynamics (purpose, operability) while the governance is robustened in the face of a complex cybersecurity environment.

### Contribution to Cyber Resilience

Phase 3 strengthens the organization’s capacity to anticipate and manage risks, raising the anticipation rate from 50% (Phase 2) to 70% and reducing the recovery time objective (RTO) to less than 8 hours for moderate incidents (example: targeted attacks of medium complexity). It reaches a CMMI 3 (defined) maturity level, consolidating robustening and conservation by means of a structured framework that ensures operational continuity and prepares the organization for more advanced controls in subsequent phases. In addition, it provides a more precise assessment of cyber resilience by means of a resilience index (R<sub>index</sub>) based on requisite variety.

### Theoretical Contributions

- W. Ross Ashby (Law of Requisite Variety): Ashby (1956) postulates that V<sub>org</sub> must be structured in order to control V<sub>environment</sub> efficiently. This phase increments V<sub>org</sub> from 10<sup>5</sup> to 5×10<sup>5</sup> by defining a control environment that conserves critical functions in the face of moderate risks (example: T1190 - Exploit Public-Facing Application).
- Nassim Nicholas Taleb (Antifragility): Taleb (2012) notes that the conservation of robust structures is a prior step to antifragility. Here, the policies and KPIs conserve operational stability, preparing the organization to benefit from future disruptive events.
- Carlos Gershenson (Complexity Sciences): Gershenson (2007) highlights that the complexity (C) of a self-organized system arises from structured interactions. The definition of controls and metrics generates a governed complexity that robustens V<sub>org</sub>, conserving essential dynamics by means of feedback.
- Dave Snowden (Cynefin - Complicated): Snowden y Boone (2007) classify this phase in the Complicated domain, where cause-effect relations require expert analysis (example: designing KPIs for T1110). The “Sense-Analyze-Respond” approach guides the structuring of the control environment.
- Otto Scharmer (Theory U - Presencing): Scharmer (2007) describes presencing as a deep connection with the internal vision of the system. This phase reflects on risks and purpose in order to design aligned controls, conserving the organizational identity while projecting itself toward resilience.
- Francisco Varela, Humberto Maturana y Ximena Dávila (Biology of Cognition and Cultural Biology): Maturana y Varela (1992) differentiate complex adaptive systems from autopoiesis, emphasizing open interactions. Dávila y Maturana (2011) underscore that the conservation of structural dynamics (example: operational continuity, purpose) is more relevant than change. This phase conserves these dynamics as the base for governance, structuring the adaptive transformation.

### Associated Controls

Select, validate, and initiate the implementation of a multi-normative control environment with metrics. Suggested controls:

- Inspired by ISO 27001 A.5.1.2 - Review of security policies: Validate policies aligned with risks and regulations (example: GDPR).
- Inspired by NIST CSF PR.AT-1 - Awareness and training: Establish a governance framework that includes initial training for key roles.
- Inspired by CIS Control 6 - Maintenance, Monitoring, and Analysis of Audit Logs: Configure basic monitoring in order to derive control metrics (example: failed access attempts).
- Inspired by ISO 22301 7.2 - Competence: Define roles and responsibilities in the governance structure for continuity and security.
- Inspired by SCF 201 - Definition of compliance metrics: Establish indicators such as % of controls implemented or time of risk mitigation.

Description: These controls create a flexible governance environment (using SCF as a base) that integrates standards such as ISO, NIST, and CIS, with metrics to measure efficacy and compliance.

## Phase 4 - Implementation of Hygienic Controls

### Specific Objective

Implement basic hygienic controls essential for mitigating common risks identified in Phase 2 (goal: reduce critical vulnerabilities by 80%), establishing a minimum security posture that protects the value chain and the organizational purpose defined in Phase 1, with an operational availability greater than 95% in the face of basic threats (example: phishing T1566, simple malware T1190 according to MITRE ATT&CK). This phase includes the application of standards such as CIS Controls, ISO 27001:2013, and NIST CSF, ensuring the robustening and the conservation of the essential dynamics in the face of a cybersecurity environment of initial complexity.

### Contribution to Cyber Resilience

Phase 4 strengthens the organization’s capacity to resist and mitigate basic threats, consolidating a preventable-incident rate of 60% (from 30% in Phase 3) and maintaining the recovery time objective (RTO) below 8 hours for simple incidents. It reaches a CMMI 3 (defined) maturity level, enhancing robustening and conservation by establishing a security baseline that protects critical assets (example: CRM, AWS servers), laying the foundations for more advanced controls in subsequent phases. In other words, it reduces basic risks (the preventable-incident rate rises from 30% to 60%), makes it possible to withstand initial threats (availability &gt; 95% during simple attacks), improves recovery (RTO &lt; 8 hours in 85% of cases), and anticipates risks (the detection rate rises from 50% to 70%), consolidating a resilient base in order to mature toward more advanced controls. In addition, it provides a more precise assessment of cyber resilience by means of a resilience index (R<sub>index</sub>) based on requisite variety.

### Theoretical Contributions

- W. Ross Ashby (Law of Requisite Variety): Ashby (1956) requires that V<sub>org</sub> control basic V<sub>environment</sub>. This phase increments V<sub>org</sub> from 5×10<sup>5</sup> to 10<sup>6</sup> by implementing controls that reduce the effective external variety (example: closing exposed ports), robustening the organizational structure.
- Nassim Nicholas Taleb (Antifragility): Taleb (2012) considers robustening as initial resistance. The hygienic controls protect against known risks (example: malware), preparing the organization for more complex events.
- Carlos Gershenson (Complexity Sciences): Gershenson (2007) highlights that simple rules generate emergent order. The hygienic controls (example: patching) robusten V<sub>org</sub> by means of a basic complexity (R), conserving operability.
- Dave Snowden (Cynefin - Simple to Complicated): Snowden y Boone (2007) place this phase in a transition from the Simple domain (clear rules, such as closing ports) to the Complicated (expert configurations). The “Sense-Categorize/Analyze-Respond” approach guides the practical implementation.
- Otto Scharmer (Theory U - Presencing): Scharmer (2007) advocates an internal vision projected outward. This phase implements controls from the reflection on risks and purpose, conserving operational stability.
- Francisco Varela, Humberto Maturana y Ximena Dávila (Biology of Cognition and Cultural Biology): Maturana y Varela (1992) differentiate complex adaptive systems from autopoiesis. Dávila y Maturana (2011) highlight conservation as a guide. The hygienic controls conserve operability and purpose (example: continuity), robustening the system in the face of initial threats.

### Associated Controls

Implement basic essential controls in order to manage initial risks. Suggested controls:

- Inspired by CIS Control 2 - Inventory and Control of Software Assets: Ensure that only authorized software is in use, reducing vulnerabilities.
- Inspired by ISO 27001 A.12.1.2 - Change control: Manage secure configurations in critical systems.
- Inspired by NIST CSF PR.AC-1 - Identities and credentials: Implement basic authentication and access control (example: strong passwords).
- Inspired by CIS Control 5 - Secure Configuration of Hardware and Software: Apply standard configurations (example: disable unnecessary services).
- Inspired by SCF 301 - Basic security monitoring: Establish simple alerts to detect common incidents (example: suspicious login attempts).

Description: These hygienic controls (inspired by CIS and NIST) mitigate basic risks, ensuring a minimum security posture before advancing to more complex controls.

## Phase 5 - Implementation of Baseline-Intermediate Controls

### Specific Objective

Implement baseline-intermediate controls in order to mitigate moderate risks identified in Phase 2 (goal: reduce residual risks by 70%), assuming a coverage of hygienic controls from Phase 4 greater than 95%. These controls address threats of medium complexity (example: brute force T1110, injection A03:2021 according to MITRE ATT&CK and the OWASP Top 10), improving information security, cybersecurity, business continuity, and incident management, with a recovery time objective (RTO) below 6 hours and an operational availability greater than 97% under moderate attacks. It is based on standards such as ISO 27001:2013, NIST CSF, CIS Controls, ISO 22301:2012, and SCF, strengthening the adaptability and conservation of organizational dynamics.

### Contribution to Cyber Resilience

Phase 5 raises the preventable-incident rate from 60% (Phase 4) to 80%, increments the anticipation rate to 85%, and consolidates a CMMI 4 (quantitatively managed) maturity level. It enhances adaptability by responding dynamically to moderate threats and conserves operational continuity, preparing the organization to withstand more complex attacks in subsequent phases. In other words, it mitigates moderate threats (the preventable-incident rate rises from 60% to 80%), makes it possible to withstand more complex attacks (availability &gt; 97% during incidents such as brute force), improves recovery (RTO &lt; 6 hours in 90% of cases), and anticipates risks (the detection rate rises from 70% to 85%), consolidating a resilient posture in order to advance toward advanced controls. In addition, it provides a more precise assessment of cyber resilience by means of a resilience index (R<sub>index</sub>) based on requisite variety.

### Theoretical Contributions

- W. Ross Ashby (Law of Requisite Variety): Ashby (1956) requires that V<sub>org</sub> control V<sub>environment</sub> of medium complexity. This phase increments V<sub>org</sub> from 10<sup>6</sup> to 5×10<sup>6</sup> by implementing controls that mitigate non-linear risks (example: T1110), robustening and adapting the structure.
- Nassim Nicholas Taleb (Antifragility): Taleb (2012) sees conservation as a step toward antifragility. The baseline-intermediate controls conserve critical functions in the face of moderate stress, preparing for greater shocks.
- Carlos Gershenson (Complexity Sciences): Gershenson (2007) highlights adaptability (T<sub>a</sub>) in complex systems. This phase adjusts controls dynamically (example: segmentation), increasing V<sub>org</sub> by means of feedback.
- Dave Snowden (Cynefin - Complex): Snowden y Boone (2007) classify this phase in the Complex domain, where cause-effect relations are emergent (example: T1110 attacks). The “Probe-Sense-Respond” approach guides experimentation with controls.
- Otto Scharmer (Theory U - Co-creating): Scharmer (2007) describes co-creating as emerging prototypes. This phase designs controls collaboratively, adapting responses from collective reflection.
- Francisco Varela, Humberto Maturana y Ximena Dávila (Biology of Cognition and Cultural Biology): Maturana y Varela (1992) differentiate complex adaptive systems. Dávila y Maturana (2011) underscore conservation (example: continuity) as a guide. The controls conserve operability, adapting themselves to moderate risks.

### Associated Controls

Deploy controls that require medium maturity, assuming hygienic controls already established. Suggested controls:

- Inspired by ISO 27001 A.12.4.1 - Event monitoring: Record and analyze security events (example: network logs).
- Inspired by NIST CSF PR.DS-5 - Protection of data in transit: Implement encryption for email and browsing (example: TLS).
- Inspired by CIS Control 7 - Email and Web Browser Protections: Filter phishing and malicious sites.
- Inspired by ISO 22301 8.4 - Incident response: Create a basic incident-management plan.
- Inspired by SCF 501 - Network segmentation: Separate critical networks in order to limit the propagation of attacks.

Description: These controls raise protection and response to an intermediate level, aligning with the growing maturity and the identified risks.

## Phase 6 - Implementation of Advanced Cyber-Resilient Controls

### Specific Objective

Implement advanced and resilient controls in order to mitigate complex threats identified in Phase 2 (goal: reduce residual risks by 90%), assuming a coverage of baseline-intermediate controls from Phase 5 greater than 95%. These controls address sophisticated threats (example: persistence T1547, ransomware according to MITRE ATT&CK), strengthening proactivity and reactivity with a recovery time objective (RTO) below 4 hours and an operational availability greater than 99% under advanced attacks. It is based on standards such as ISO 27001:2013, NIST CSF, CIS Controls, ISO 22301:2012, SCF, OWASP SAMM, and MITRE Defend, enhancing adaptability and antifragility.

### Contribution to Cyber Resilience

Phase 6 raises the preventable-incident rate from 80% (Phase 5) to 95%, increments the anticipation rate to 90%, and reaches a CMMI 5 (optimized) maturity level. It strengthens adaptability and antifragility by allowing the organization not only to resist, but to improve in the face of complex attacks (example: APTs), consolidating a resilient posture capable of withstanding and learning from disruptive events. In other words, it mitigates complex threats (the preventable-incident rate rises from 80% to 95%), makes it possible to withstand advanced attacks (availability &gt; 99% during incidents such as APTs), improves recovery (RTO &lt; 4 hours in 95% of cases), and anticipates risks (the detection rate rises from 85% to 95%), consolidating a fully resilient organization capable of adapting dynamically. In addition, it provides a more precise assessment of cyber resilience by means of a resilience index (R<sub>index</sub>) based on requisite variety.

### Theoretical Contributions

- W. Ross Ashby (Law of Requisite Variety): Ashby (1956) requires that V<sub>org</sub> equal or exceed complex V<sub>environment</sub> (≈10<sup>7</sup>). This phase increments V<sub>org</sub> to 8×10<sup>6</sup> with advanced controls, adapting to sophisticated threats (example: T1547).
- Nassim Nicholas Taleb (Antifragility): Taleb (2012) defines antifragility as improvement under stress. The advanced controls (example: threat hunting) convert chaotic events into learning opportunities, enhancing V<sub>org</sub>.
- Carlos Gershenson (Complexity Sciences): Gershenson (2007) highlights learning (L<sub>r</sub>) in complex systems. This phase increments V<sub>org</sub> by means of dynamic post-event adjustments, strengthening antifragility.
- Dave Snowden (Cynefin - Complex to Chaotic): Snowden y Boone (2007) place this phase between Complex (experimental emergence) and Chaotic (immediate action). The “Probe-Sense-Respond” and “Act-Sense-Respond” approaches guide the management of threats such as T1547.
- Otto Scharmer (Theory U - Co-creating and Co-evolving): Scharmer (2007) describes co-creating and co-evolving as scalable prototypes. This phase co-creates advanced solutions (example: hunting), evolving collective resilience.
- Francisco Varela, Humberto Maturana y Ximena Dávila (Biology of Cognition and Cultural Biology): Maturana y Varela (1992) see adaptive systems as open. Dávila y Maturana (2011) highlight conservation as a guide. The controls conserve learning and continuity, adapting themselves antifragilely to chaos.

### Associated Controls

Implement mature controls that confer cyber resilience by means of recurrent and formalized practices. Suggested controls:

- Inspired by ISO 27001 A.16.1.5 - Incident response: Formalize a response team and process (example: internal CERT).
- Inspired by NIST CSF RS.AN-1 - Incident analysis: Investigate events in order to improve defenses.
- Inspired by CIS Control 19 - Incident Response and Management: Establish detailed and tested plans.
- Inspired by ISO 22301 8.5 - Business continuity: Implement and test disaster-recovery plans.
- Inspired by SCF 601 - Threat hunting: Proactively search for advanced threats on the network.

Description: These controls, based on redundancy and maturity, ensure resilience in the face of complex threats, strengthening the capacity for recovery.

## Phase 7 - Transforming the Cybersecurity Culture

### Specific Objective

Develop a sustainable cybersecurity culture that transcends from the individual to the organizational within a period of 90 business days, reaching a level where 90% of employees report incidents and 95% of processes are resilient, assuming a coverage of advanced controls from Phase 6 greater than 95%. This phase fosters awareness, training, and communication in the face of complex threats (example: phishing T1566, vulnerabilities A01:2021 according to MITRE ATT&CK and the OWASP Top 10), consolidating an antifragile organization with a recovery time objective (RTO) below 4 hours and an operational availability greater than 99.5% under any incident. It is based on standards such as ISO 27001:2013, NIST CSF, CIS Controls, ISO 22301:2012, and SCF, strengthening cultural adaptability and antifragility.

### Contribution to Cyber Resilience

Phase 7 maximizes the anticipation rate at 95%, raises the preventable-incident rate to 98%, and consolidates a CMMI 5 (optimized) maturity level. It enhances adaptability, conservation, and antifragility by involving all organizational levels, transforming the culture into a resilient system that not only resists, but thrives in the face of cybersecurity challenges of any magnitude, including chaotic events (example: zero-day attacks). In other words, it maximizes anticipation (the detection rate rises from 85% to 95%), makes it possible to withstand complex threats (availability &gt; 99.5% during incidents), ensures rapid recovery (RTO &lt; 4 hours in 98% of cases), and fosters adaptation (voluntary reporting rate &gt; 90%), consolidating a fully resilient organization capable of evolving in the face of any threat. In addition, it provides a more precise assessment of cyber resilience by means of a resilience index (R<sub>index</sub>) based on requisite variety.

### Theoretical Contributions

- W. Ross Ashby (Law of Requisite Variety): Ashby (1956) requires that V<sub>org</sub> ≥ V<sub>environment</sub> (≈ 10<sup>7</sup>). This phase raises V<sub>org</sub> by integrating the collective culture, adapting to all of the external variety by means of resilient behaviors.
- Nassim Nicholas Taleb (Antifragility): Taleb (2012) defines antifragility as improvement under chaos. The resilient culture converts incidents into collective learning (example: post-phishing reports), maximizing V<sub>org</sub> in an antifragile manner.
- Carlos Gershenson (Complexity Sciences): Gershenson (2007) highlights cultural entropy (H<sub>c</sub>) as diversity of responses. This phase increments V<sub>org</sub> by means of dynamic human interactions, strengthening antifragility.
- Dave Snowden (Cynefin - Complex): Snowden y Boone (2007) classify this phase as Complex, with emergent responses (example: voluntary reports). The “Probe-Sense-Respond” approach guides the experimental cultural transformation.
- Otto Scharmer (Theory U - Co-evolving): Scharmer (2007) describes co-evolving as the scalability of collective solutions. This phase transforms the culture from co-creation, evolving toward a collective resilience.
- Francisco Varela, Humberto Maturana y Ximena Dávila (Biology of Cognition and Cultural Biology): Maturana y Varela (1992) see adaptive systems as open. Dávila y Maturana (2011) highlight conservation (example: values, purpose) as a guide. The culture conserves essential dynamics, adapting itself antifragilely to chaos.

### Associated Controls

Develop a cybersecurity culture from the particular (individuals) to the general (organization). Suggested controls:

- Inspired by ISO 27001 A.7.2.2 - Awareness and training: Train employees in risks and good practices.
- Inspired by NIST CSF PR.AT-2 - Training for privileged personnel: Train administrators in advanced security.
- Inspired by CIS Control 14 - Security Awareness and Skills Training: Conduct drills (example: phishing campaigns).
- Inspired by SCF 701 - Culture measurement: Assess attitudes and behaviors by means of surveys or metrics (example: % of employees who report incidents).
- Inspired by ISO 22301 7.3 - Communication: Foster a shared security narrative in the organization.

Description: These controls transform the culture by empowering individuals, aligning with the idea of change from the particular to the general.

## Quantification of the Kolm3na Model

The mathematical measurement of the indicators of the Kolm3na model, including the Cyber Resilience Index (R<sub>index</sub>), organizational variety, the four capacities (conservation, robustness, adaptation, and antifragility), and the phases, deliver a structured approach that integrates the theoretical contributions of the model and metrics derived from related controls.

The Kolm3na model is a multidimensional framework inspired by the structure of a beehive, designed to mature the cyber resilience of organizations through seven progressive phases. It is based on W. Ross Ashby’s Law of Requisite Variety, which establishes that an organization’s internal variety (V<sub>org</sub>) must equal or exceed the external variety of threats (V<sub>environment</sub>) for effective control. The model integrates three dimensions—personal, organizational, and state—and is aligned with standards such as ISO 27001, NIST CSF, and CIS Controls. The four key capacities (conservation, robustness, adaptation, and antifragility) are developed throughout the phases, increasing V<sub>org</sub> from approximately 10<sup>3</sup> initial states to ≥ 10<sup>7</sup> states in phase 7, while V<sub>environment</sub> is estimated at 10<sup>7</sup> states.

### Measurement of the Cyber Resilience Index (Rindex)

The Rindex is an assessment based on requisite variety, that is, the relation between V<sub>org</sub> and V<sub>environment</sub>. Given that V<sub>org</sub> increases through the phases and V<sub>environment</sub> is constant, a mathematical formula is proposed that normalizes this growth:

<p class="formula" markdown>**R**<sub>index</sub> **= ( ( log**<sub>10</sub> **(V**<sub>org</sub>**) − 3) / 4) × 100**</p>

Explanation: This formula maps the growth of V<sub>org</sub> from the initial state (V<sub>org</sub> = 10<sup>3</sup>, log<sub>10</sub>(10<sup>3</sup>) = 3) to the final objective (V<sub>environment</sub> = 10<sup>7</sup>, log<sub>10</sub>(10<sup>7</sup>) = 7). The denominator (4) is the difference between log<sub>10</sub>(10<sup>7</sup>) and log<sub>10</sub>(10<sup>3</sup>), which ensures that R<sub>index</sub> varies from 0% to 100%.

Practical example: If V<sub>org</sub> = 10<sup>5</sup> (log<sub>10</sub>(10<sup>5</sup>) = 5), then R<sub>index</sub> = ((5 - 3)/4) \* 100 = (2/4) \* 100 = 50%. This means that the organization has reached 50% of its resilience capacity in comparison with the objective.

This metric provides a general view of progress, easy to understand as a percentage, without the need for complex calculations.

### Measurement of Organizational Variety (Vorg)

V<sub>org</sub> represents the internal variety of the organization’s responses to cyber threats. Given that the model specifies target values for V<sub>org</sub> in each phase (for example, 10<sup>4</sup> in phase 1, 10<sup>7</sup> in phase 7), V<sub>org</sub> will be measured by assessing progress in the phases. Target values of V<sub>org</sub> by phase:

- Phase 0 (initial): 10<sup>3</sup>
- Phase 1: 10<sup>4</sup>
- Phase 2: 10<sup>5</sup>
- Phase 3: 5x10<sup>5</sup>
- Phase 4: 10<sup>6</sup>
- Phase 5: 5x10<sup>6</sup>
- Phase 6: 8x10<sup>6</sup>
- Phase 7: 10<sup>7</sup>

Calculation of V<sub>org</sub>: If phase k is completely completed and phase k+1 is at p% completed (0 ≤ p ≤ 1), then:

<p class="formula" markdown>**Vorg = Vorg**<sub>k</sub> **× ( Vorg**<sub>k+1</sub> ** / Vorg**<sub>k</sub> **)**<sup>p</sup></p>

This formula interpolates exponentially between the target values, reflecting the non-linear growth of V<sub>org</sub>. For example, if phase 2 is completed (V<sub>org</sub> = 10<sup>5</sup>) and phase 3 is at 50% (p = 0.5), then V<sub>org</sub> = 10<sup>5</sup> \* (5x10<sup>5</sup> / 10<sup>5</sup>)<sup>0.5</sup> = 10<sup>5</sup> \* 5<sup>0.5</sup> ≈ 2.236 x 10<sup>5</sup>.

How to determine p: p is calculated as the average of the completeness of the controls or metrics defined for phase k+1. For example, if the phase has 10 controls and 5 are implemented, p = 0.5.

This approach makes it possible to measure continuous progress, even if a phase is not completely finished, and is intuitive in reflecting the exponential increase of capacities.

### Measurement of the Four Capacities

The four capacities (conservation, robustness, adaptation, and antifragility) are developed throughout the phases and can be measured by means of specific KPIs, derived from related controls and interdisciplinary theories. Below, metrics are proposed for each one, normalized from 0 to 100 and averaged in order to obtain a score per capacity:

| Capacity | Description | Proposed KPIs |
|---|---|---|
| Conservation | Maintain essential functions during disruptions. | - Availability of critical systems during attacks (% uptime).<br />- Recovery time objective (RTO, in hours, compared with the target).<br />- Success in business-continuity tests (%). |
| Robustness | Resist perturbations without collapsing. | - Percentage of vulnerabilities patched within a deadline.<br />- Number of security incidents prevented.<br />- Compliance with security standards (%). |
| Adaptation | Adjust responses dynamically to changes. | - Frequency of updates of security policies (per year).<br />- Average time to implement new technologies (in days).<br />- Number of security-training sessions per year. |
| Antifragility | Improve in the face of stress and unpredictable events. | - Number of improvements implemented post-incident.<br />- Reduction in the frequency or severity of incidents (%).<br />- Rate of incident reports by employees (%). |

Normalization: Each KPI is scaled from 0 to 100 using the min-max method: (value - minimum) / (maximum - minimum) × 100, adjusted according to the context. For example, for RTO, if the objective is 4 hours and the current one is 6, the KPI could be (4/6)\*100 = 66.67%.

These metrics make it possible to assess each capacity independently, facilitating the identification of areas of improvement and aligning with the objectives of each phase.

### Measurement by Phases

Each phase of the Kolm3na model has specific objectives and associated metrics, which can be measured in order to assess its progress. Below, an expanded list of metrics by phase is detailed, considering the theoretical contributions and related controls, as can be drawn from the analysis of phase 1 and the extrapolation to the others:

| Phase | Principal Objective | Proposed Metrics (Examples) |
|---|---|---|
| Phase 1: Understanding the Business | Identify critical assets and organizational purpose. | - Percentage of critical assets identified (objective: 90%).<br />- Existence of an approved security policy (yes/no).<br />- Percentage of critical processes with a completed business impact analysis (BIA) (objective: 90%).<br />- Accuracy of the classification of assets (percentage correctly classified).<br />- Stakeholder satisfaction score in the understanding of the context (survey).<br />- Percentage of interviewees, stakeholders, with knowledge in cybersecurity (objective: 90%). |
| Phase 2: Dynamic Risk Analysis | Quantify inherent and residual risks. | - Percentage of risks identified and quantified.<br />- Coverage of vulnerability identification in critical assets.<br />- Coverage of threat identification in critical assets.<br />- Accuracy of the risk assessments (correlation with real incidents).<br />- Frequency of updates of risk assessments.<br />- Coverage of risk scenarios in simulations (for example, Monte Carlo).<br />- Reduction in unidentified risks. |
| Phase 3: Definition of the Control Environment and Governance Structure | Design governance framework and metrics. | - Existence of a governance framework (yes/no).<br />- Number of KPIs defined for security.<br />- Alignment of KPIs with business objectives (score).<br />- Frequency of governance meetings.<br />- Level of stakeholder participation in governance processes. |
| Phase 4: Implementation of Hygienic Controls | Mitigate common risks. | - Percentage of basic controls implemented (for example, CIS Top 20).<br />- Reduction in common vulnerabilities (%).<br />- Time to patch critical vulnerabilities.<br />- Completion rate of user-awareness trainings.<br />- Incident-detection rate for basic threats. |
| Phase 5: Implementation of Baseline-Intermediate Controls | Manage moderate risks. | - Percentage of intermediate controls implemented.<br />- Reduction in moderate risks (%).<br />- Effectiveness of access-control measures.<br />- Success rate in penetration tests.<br />- Compliance with regulatory requirements (%). |
| Phase 6: Advanced Cyber-Resilience Controls | Implement controls for complex threats. | - Percentage of advanced controls implemented.<br />- Capacity to detect and respond to sophisticated attacks.<br />- Mean time to detect (MTTD) and to respond (MTTR).<br />- Success rate in red-team exercises.<br />- Integration of threat intelligence. |
| Phase 7: Transformation of the Cybersecurity Culture | Develop a sustainable culture. | - Employee participation in security initiatives (%).<br />- Rate of incident reports by employees (%).<br />- Scores in cultural assessments of security (survey).<br />- Number of security champions or advocates.<br />- Continuous-improvement metrics (for example, lessons learned implemented). |

Calculation of the score by phase: For each metric, (current value / target value) × 100 is calculated, with a limit of 100%. If the metric is binary (yes/no), 100% is assigned if it is “yes” and 0% if it is “no”. The general score of the phase may be the average of the metrics, ensuring coherence with the purposes of the model, such as the protection of critical assets in phase 1 or the prevention of incidents in phase 6.

The measurement ensures coherence by linking R<sub>index</sub> with the progress of V<sub>org</sub>, measuring the capacities by means of specific KPIs and assessing each phase with metrics aligned to its objectives. The theoretical contributions reviewed in this book have been considered, such as systems theory, complexity, and the antifragility of Nassim Nicholas Taleb, as well as standard practices of cyber resilience, specifically of the World Economic Forum “The Cyber Resilience Index Advancing Organizational Cyber Resilience”. These measurements allow a quantitative assessment that reflects the purpose of the model of transforming organizations into adaptive and resilient systems in the face of cyber threats.
