# Cloud Security

### Notes for the Cloud Security course from Cisco Networking Academy (CCSK-CSA).

## Topics:

1. [Introduction to Cloud](#Introduction-to-Cloud)

1. [Infrastructure Security for Cloud](#Infrastructure-Security-for-Cloud)

1. [Managing Cloud Security & Risk](#Managing-Cloud-Security-Risk)

1. [Data Security for Cloud](#Data-Security-for-Cloud)

1. [Securing Cloud Applications, Users & Related Technologies](#Securing-Cloud-Applications-Users--Related-Technologies)

1. [Cloud Security Operations](#Cloud-Security-Operations)
 
<br>

## Introduction to Cloud

1. [Introduction & Cloud Architecture](#introduction--cloud-architecture)
1. [Cloud Essential Characteristics](#cloud-essential-characteristics)
1. [Cloud Service Models](#cloud-service-models)
1. [Cloud Deployment Models](#cloud-deployment-models)
1. [Shared Responsibilities](#shared-responsibilities)

### Introduction & Cloud Architecture

* Resource pools are collections of physical resources such as Network, Compute and Storage. Building these involves two techniques:

    1. Abstraction (Virtualization) - Hypervisors, software-defined networking, storage abstraction.
    2. Automation (Orchestration) - Provision, Deprovision, Resize.

* Traditional virtualization - manual abstraction of resource pools; not elastic, and no self-service.

* Cloud computing - on-demand, dynamic, collection of resources and services, abstracted and automated; user-friendly.

* Benefits of cloud computing - Agility, Resiliency, Economics.

### Cloud Essential Characteristics

* NIST Model of Cloud Computing:

![NIST Model of Cloud Computing](Images/nist_model_cloud.jpg)

* Essential characteristics - Broad network access, rapid elasticity, measured service, on-demand self-service, resource pooling.

* Multitenancy - allowing multiple consumers to use a shared resource pool. Its features are:

  * Policy-driven enforcement
  * Segmentation
  * Isolation
  * Governance
  * Service levels
  * Chargeback/Billing models

### Cloud Service Models

* SPI stack model:

![Cloud Service Models(SPI)](Images/iaas.jpg)

* Infrastructure as a Service (IaaS) - provisions basic computing resources; consumer deploys, runs any software.

* Platform as a Service (Paas) - app dev frameworks, middleware and functions (databases, message queues, etc.); deploy consumer-created apps onto cloud infra, created using languages and tools supported by cloud provider.

* Software as a Service (Saas) - consumer uses the provider's apps; not necessarily based on Iaas or Paas; user does not manage underlying cloud infra.

### Cloud Deployment Models

* Types of deployment models:

  * Public Cloud - cloud infra available publicly
  * Private Cloud - operated for a single organisation only
  * Community Cloud - operated by and for a specialized community
  * Hybrid Cloud - cloud infra is composition of multiple deployment models

![Deployment Models](Images/deployment_models.png)

* Hybrid Cloud:

![Hybrid Cloud](Images/hybrid_cloud.png)

* Logical Model:

  * Infrastructure - core computing components
  * Metastructure (Management plane) - protocols interfacing between infra and other layers
  * Applistructure - structure and services used for apps
  * Infostructure - info, content, databases, etc.

### Shared Responsibilities

* Shared Responsibilities Model:

![Shared Responsibilities Model](Images/shared_responsibilities.png)

* Security impact of service model:

![Security impact of service model](Images/security_impact_model.png)

* Cloud Security considerations:

  * Identify requirements
  * Provider, service and deployment models
  * Architecture
  * Assess and design security controls, control gaps
  * Manage changes

<br>

## Infrastructure Security for Cloud

1. [Introduction to Infrastructure Security for Cloud Computing](#introduction-to-infrastructure-security-for-cloud-computing)
2. [Software Defined Network](#software-defined-network)
3. [Cloud Network Security](#cloud-network-security)
4. [Securing Compute Workloads](#securing-compute-workloads)
5. [Management Plane Security](#management-plane-security)
6. [Business Continuity & Disaster Recovery](#business-continuity--disaster-recovery)

### Introduction to Infrastructure Security for Cloud Computing

* Macro layers (bottom to top) - Base Infra, Virtualized Infra, and Management Plane.

* Cloud security broadly covers components such as infra, hypervisors, network and management plane. Its advantages include:

  * Reduced capital expenditure
  * Better agility, resiliency
  * Better economic and security benefits

* Simplified Infrastructure Components:

![Simplified Infra Components](Images/simplified_infra_comp.png)

* Securing cloud infrastructure:

  * Harden hosts
  * Harden infra services
  * Secure networks
  * Secure architecture
  * Harden management plane

### Software Defined Network

* Underlying Iaas Networks:

![Underlying Iaas Networks](Images/underlying_iaas_networks.png)

* While building underlying networks for cloud, it is recommended to:

  * Use separate physical networks (not VLANs).
  * Isolate the cloud networks from the LAN.

* Virtual networks:

  * Have same security concerns of a physical network (as it runs on top of one).
  * May provide a simpler stack to build private cloud.
  * Can include inherent security capabilities.

* Types of virtual networks:

  1. VLAN:

     * Leverage existing technology
     * Made for network segregation
     * Not effective in security
     * Limitations in cloud

  2. SDN:

     * Decouple network control plane from underlying hardware
     * Does not have limitations like traditional LAN
     * Flexibility, multiple implementations (API-enabled)
     * Rely on packet encapsulation
     * Effective in security

* SDN security benefits:

  * Easier isolation
  * Topology not limited to physical structure
  * SDN firewalls & security groups
  * Policies & controls

* SDN firewalls & security groups:

  * Policy-based
  * No additional hardware/software
  * Default-Deny usually
  * Apply on per-asset level (managed outside the asset)
  * Integrated into core SDN logic

### Cloud Network Security

* We can control the blast radius with virtual networks & cloud accounts using isolation.

* Losing network visibility is a common issue in virtual networks.

* Third-party security tools - pros & cons:

![Third-party security tools](Images/third_party_security_tools.png)

* Bastion virtual network - hybrid cloud network connecting isolated networks (cloud) and dedicated networks (data center).

* Provider & Consumer responsibilities:

  1. Provider:

     * Security of virtualization technology and management infra
     * Exposing security controls
     * Disabling attack surface

  2. Consumer:

     * Proper virtual network design
     * Implementing virtual security controls
     * Securing metastructure

### Securing Compute Workloads

* For securing workloads like virtual machines, stored procedures, code execution:

  * Configure environment securely
  * Implement application security fundamentals
  * Implement monitoring/logging

* Impact on traditional workload security controls:

![Impact on traditional workload security controls](Images/impact_on_traditional_controls.png)

* Compute workloads:

  * Standard/Long running - managed like traditional servers, less secure
  * Automated configuration management - VM configured using template/policy-based tool; manual changes disabled; moderately secure
  * Immutable - based on images and automatically deployed; login disabled to prevent changes; can be hardened for better security.

* Creating immutable images with deployment pipelines:

![Immutable images and deployment pipelines](Images/immutable_images.png)

* Provider & Consumer responsibilities:

  1. Provider:

     * Workload isolation
     * Underlying infra security
     * Securing virtualization tech
     * Providing users security controls
     * Protecting volatile memory

  2. Consumer:

     * Security settings and controls
     * Monitoring, logging
     * Image asset management
     * Dedicated hosting if required

* Compute security recommendations:

  * Leverage immutable workloads if possible.
  * Maintain security controls for standard workloads using cloud-aware tools.
  * Store logs outside workloads.
  * Comply with cloud provider limitations on assessments and pentesting.

### Management Plane Security

* Management plane:

  * Key functions - provisioning resources, starting/stopping/terminating, config resources
  * Security considerations - authentication, access control, logging/monitoring
  * Access methods - Web console (MFA), API (REST, uses keys/tokens)
  * All connections should always use TLS

* Management plane security:

  * Secure root account
  * Manage non-root users
  * Enable monitoring/auditing

* Root account security:

  * Enable hardware MFA (multi-factor authentication)
  * Use isolated credentials
  * Use account security questions
  * Never use account except for emergencies

* Cloud IAM (Identity & Access Management):

  * Role-based access control (RBAC)
  * Variable granularity across providers
  * Variable granularity within product lines
  * Integrate with SSO or directory services

* Privileged users (from highest to lowest) - root, super-admin, service admin, service.

* Monitoring/auditing:

![Monitoring/Auditing Management Plane](Images/monitoring_plane.png)

### Business Continuity & Disaster Recovery

* Cloud platforms should be:

  * Architected for failure and resiliency
  * Designed for high availability in cloud provider using Availability Zones
  * Prepared for graceful failure in case of cloud provider outage

* Key aspects of BC/DR:

  * Continuity within provider/platform
  * Preparing for and managing cloud provider outages
  * Portability

* The entire stack should be covered:

  * Metastructure - cloud configuration, IAM, monitoring, compliance artifacts; software-defined infra is key.
  * Infrastructure - core config, leverage provider resiliency capabilities.
  * Infostructure - leverage resilient provider storage; keep backups for rapid restore.
  * Applistructure - PaaS limitations, downtime; adopt chaos engineering.

<br>

## Managing Cloud Security & Risk

1. [Governance](#governance)
2. [Managing Cloud Security Risk](#managing-cloud-security-risk)
3. [Compliance](#compliance)
4. [Legal Considerations for Cloud](#legal-considerations-for-cloud)
5. [Audit](#audit)
6. [CSA Tools](#csa-tools)

### Governance

* Simplified hierarchy - governance -> enterprise risk management -> information risk management -> information security.

* Tools of cloud governance - contracts (relation between provider and customer defined), supplier assessments, compliance reporting.

* From governance to risk - governance -> risk tolerance -> supplier assessment -> contracts -> shared responsibilities model -> risk management.

### Managing Cloud Security Risk

* Types of Risk management:

  * Enterprise risk management - providing value to stakeholders; measure, manage and mitigate uncertainty.

  * Information risk management - aligning risk management to tolerance of data owner; subset of enterprise risk management; primary means of decision support on CIA of assets.

* Service model effects:

![Service Model Effects](Images/service_model_effects.png)

* Deployment model effects:

![Deployment Model Effects](Images/deployment_model_effects.png)

* Tradeoff considerations:

  * Lesser physical control over assets and lower need to manage risks the provider accepts.

  * More reliance on SLA, contracts and assessments (instead of testing); higher requirement to manage relationship and stay updated.

* Cloud risk management tools:

  * Request documentation
  * Review security program
  * Review legal, regulatory, industrial, contract obligations
  * Evaluate service based on context of info assets involved
  * Evaluate provider

* Governance and Risk recommendations:

  * Identify shared responsibilites of security and risk management based on chosen service and deployment model.

  * Deploy cloud governance framework as per industry best practices and standards.

  * Understand how contract impacts the governance framework.

  * Develop process for cloud provider assessments.

  * Cloud provider re-assessments should occur on an automated and scheduled basis.

  * Cloud provider should offer easy access to documentation, reports.

  * Align risk requirements to assets involved and their risk tolerance.

  * Create risk management and risk mitigation methodology to assess every risk in space.

  * Use controls to manage residual risks.

  * Use tooling to track approved providers based on asset type, cloud usage, management.

### Compliance

* Sources of obligations include legislation, contracts, regulations (broad-based or industry-specific).

* Compliance validates awareness of corporate obligations and adhering to it; audits are key tools of proving compliance.

* Cloud changes compliance:

  * Cloud customer is responsible for compliance and has to rely on provider as well.
  
  * Cloud customers rely more on third-party assessments.

  * The cloud metastructure may span jurisdictions, while the assets don't, so this must be integrated into compliance activities.

  * Not all cloud providers and services are within same audit/certification scope.

* Compliance inheritance - if a provider's service is compliant with a standard, then consumers can build compliant services using that service; however, this does not guarantee compliance.

* Compliance, audit and assurance should be continuous.

### Legal Considerations for Cloud

* APAC:
  
  * Australia - Privacy Act of 1988, Australian Consumer Law (ACL)
  
  * China - 2017 Cyber Security Law

  * Japan - Act on the Protection of Personal Information (APPI)

  * Russia - Data protection laws

* EMEA:

  * European Union & European Economic Area - 2018 General Data Protection Regulation (GDPR), 2022 Directive on Privacy and Electronic Communications, Network Information Security Directive (NIS Directive).

  * Countries outside EU/EEA - 1995 EU Data Protection Directive

* Americas:

  * Central & South - European directive 95/46/EC, APEC Privacy Framework

  * Canada - Personal Information Protection and Electronic Documents Act (PIPEDA)

  * US - no single national law for data protection & regulation

  * US federal laws - Children's Online Privacy Protection Act of 1998 (COPPA), Accountability Act of 1996 (HIPAA)

* Industry standards - created by private organisations, so these are not laws.

* Contract terms - pricing, allocation of risk/responsibility, termination, representation & warranties, data ownership and location, SLA, PLA (privacy level agreement).

### Audit

* Audits/Assements/Attestations can vary across providers with different focuses.

* Attestations are legal statements; providers may be required by the auditor to have an NDA with customer before releasing.

* Cloud providers should have a rigorous portfolio of compliance attestations to support customers.

* Previous Audit results:

![Previous Audit results](Images/prev_audit_results.png)

* Artifacts of compliance:

  * Policy & procedure documentation

  * Audit logs

  * Activity reporting

  * System config details

* In cloud, assessing risk (collecting audit evidence) can be challenging; understand requirements for logging and what data to collect.

* Due to evolving nature of cloud, frequent assessment is required.

### CSA Tools

* CCM (Cloud Controls Matrix):
  
  * A controls framework for organizations to operate securely when cloud services are utilized.

  * Intended for cloud providers, SaaS providers, end-user services; designed by SMEs.

  * Provides security principles to providers for best practices and assists customers to assess providers; standardized guidance.

  * Addresses intra- and inter-org challenges by delineating control ownership.

  * Aids in internal and external assessments and audits.

* CAIQ (Consensus Assessments Initiative Questionnaire):

  * Assesses the security postures of a cloud service provider.

  * To standardize approach of validation of cloud provider's security.

  * Streamlines compliance assessments and improves communication.

* STAR (Security, Trust & Assurance Registry):

  * Promotes security governance, assurance and compliance in cloud.

  * Third-party resources that encompass transparency, auditing and standards harmonization.

  * Offers self-assessment, third-party certification and attestation, and continuous auditing.

  * Customers can access security documentation for cloud providers from a single trusted repo.

* STARWatch:

  * SaaS application to help cloud providers manage compliance with CSA STAR requirements.

  * Helps in adoption and implementation of CCM and CAIQ; streamlines compliance efforts.

  * Allows users to create, edit, import and export CAIQs.

  * Incorporates a maturity model to measure evolution of security posture of organization.

<br>

## Data Security for Cloud

1. [Cloud Data Storage & Data Moving to the Cloud](#cloud-data-storage--data-moving-to-the-cloud)
2. [Securing Data in the Cloud](#securing-data-in-the-cloud)
3. [Encryption for IaaS](#encryption-for-iaas)
4. [Encryption for Paas & SaaS](#encryption-for-paas--saas)
5. [Encryption Key Management](#encryption-key-management)
6. [Other Data Security Options](#other-data-security-options)
7. [Data Security Lifecycle](#data-security-lifecycle)

### Cloud Data Storage & Data Moving to the Cloud

* Cloud data storage is based on abstraction/virtualization and does not use off-the-shelf tech.

* Major cloud data storage types:

  * Volume - virtual hard drive for VM

  * Object - resilient file storage via API

  * Database - relational, non-relational

  * Application/Platform - CDN, SaaS for file storage, etc.

* Management of data migrating to the cloud can include components such as DAM (Database Access Monitoring), CASB (Cloud Access Security Brokers), DLP (Data Loss Prevention) and URL (Uniform Resource Locator Filtering).

* CASB, or Cloud Security Gateways, has three key functions - Discover, Monitor and Protect.

### Securing Data in the Cloud

* Access controls are the most foundational security controls; includes management plane, public & internal sharing controls, and app-level controls.

* Granularity of access controls varies between platforms and services.

* An entitlement matrix is the documentation of authorizations.

### Encryption for IaaS

* Cloud data encryption layers:

  * Application

  * Database

  * File/API

  * Volume storage

* Any cloud encryption system has the following components - data, encryption engine and the keys.

* Volume Storage Encryption:

![Volume storage encryption](Images/vol_storage_encryption.png)

* For object storage encryption, we can encrypt data on client side, server side or through storage proxies.

### Encryption for Paas & SaaS

* Encrypting PaaS can have 3 major options:

  * Application - Encrypt within app code; encrypt before sending to platform

  * Database - Transparent Database Encryption (TDE)

  * Other - Integrated into provider platform; customer-managed key options

* For PaaS encryption, volatile memory and swap files may be issues.

* SaaS encryption has two types:

  * Provider-managed - may offer customer-managed keys; commonly used.

  * Customer-managed - proxy encryption requires external tool/service; complex.

### Encryption Key Management

* Cloud key management techniques:

  * HSM/Appliance

  * Virtual appliance/software (dedicated tenancy)

  * Hybrid

  * Cloud provider service

* Providers encrypt customer data in their organizations, it's built into their platform; customers can also manage keys using BYOK (Bring Your Own Key).

* Cloud key management options:

  * Provider-managed - cloud provider manages encryption; customer owns keys, but provider manages.

  * 3rd party/customer managed - we own the keys, provider may manage; encryption management and data storage handled by cloud provider; good for SaaS and PaaS.

  * Customer key manager - virtual appliance option; we manage keys and encryption; good for IaaS.

  * HSM - used in hybrid cloud scenarios; very secure.

### Other Data Security Options

* Good architectural decisions can optimize security.

* Data Security controls:

  * Auditing, Monitoring & Alerting

  * Provider-specific controls

  * Data Loss Prevention (DLP)

  * Enterprise Rights Management/Digital Rights Management (ERM/DRM)

* Data masking is crucial for test data generation and to ensure production data is not exposed in dev environments.

### Data Security Lifecycle

* Data Security Lifecycle is a tool to help model the security controls.

* Data Security Lifecycle:

![Data Security Lifecycle](Images/data_sec_lifecycle.png)

* The lifecycle does not address location or how data is accessed, so we have multiple data security lifecycles.

* Mapping elements across data security lifecycle is done using actors, functions and locations, mapped against potential and allowed actions using security controls.

* An entitlement matrix can be created for determining access controls.

<br>

## Securing Cloud Applications, Users & Related Technologies

1. [Secure Software Development Lifecycle (SSDLC)](#secure-software-development-lifecycle-ssdlc)
2. [Testing & Assessment](#testing--assessment)
3. [DevOps & Immutable](#devops--immutable)
4. [Secure Operations, Architecture & Related Technologies](#secure-operations-architecture--related-technologies)
5. [Identity & Access Management (IAM) Definitions](#identity--access-management-iam-definitions)
6. [Identity & Access Management (IAM) Standards](#identity--access-management-iam-standards)
7. [Identity & Access Management (IAM) in Practice](#identity--access-management-iam-in-practice)

### Secure Software Development Lifecycle (SSDLC)

* How Cloud changes AppSec:

  * Opportunities:

    * Higher baseline security
    * Agility
    * Isolated environments
    * Independent VMs for microservices
    * Elasticity
    * DevOps
    * Unified interface

  * Challenges:

    * Limited visibility
    * Increased app scope
    * Changing threat models
    * Reduced transparency

* AppSec phases:

  * Secure Design & Development - training, SSDLC, pre-deploy testing

  * Secure Deployment - code review, testing, vulnerability assessment, deployment

  * Secure Operation - change management, app defenses, ongoing assessment, activity monitoring

* SSDLC framework:

![SSDLC framework](Images/ssdlc.png)

* Impact of cloud on SSDLC:

  * Risks change; more support from cloud provider

  * Large changes in visibility & control

  * Management plane and metastructure part of threat model

  * DevOps; managed via APIs

* Secure Design & Development:

![Secure Design & Development](Images/secure_design_and_dev.png)

* Threat modeling is done to get a view of all possible threats; one example is STRIDE (Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege). The threat models are later mapped to their countermeasures.

### Testing & Assessment

* Testing is not isolated to secure development or secure deployment, these testing phases overlap.

* Secure Development & Testing - the implementation of tests changes in cloud:

  * Code review - manual; encompasses cloud APIs for API calls
  
  * Static analysis testing - SAST (static appsec testing); checks for cloud creds, API calls

  * Unit, regression, functional testing - standard testing; to test for security functions

* Secure Deployment & Testing - vulnerability assessment, penetration testing & dynamic analysis:

  * cloud-specific tools and features to be used

  * developers and cloud admins should be included in scope of penetration tests

  * allow pentesters authorized access to break isolation

* Vulnerability Assessment in Cloud:

  * Test images in pipeline
  * Use host-based agent
  * Traditional network assessment (with permission)

### DevOps & Immutable

* DevOps - technical process around continuous integration/delivery and automation.

* Security benefits of DevOps:

  * Greater standardization
  * Automated testing
  * Improved auditing
  * Leverage automation to improve security operations

* DevOps and Continuous Integration:

![DevOps and Continuous Integration](Images/devops_ci.png)

* Immutable & Infrastructure as Code (IaC) - infra stack, VMs and containers defined in templates in version controls; environments rebuilt based on updated config. Easy to rebuild/rollback environment.

* Security benefits of IaC - consistency, control, auditability.

### Secure Operations, Architecture & Related Technologies

* Secure operations:

  * After app is deployed and running in cloud

  * Focus on management plane

  * Monitor for changes in environment

  * Do not neglect ongoing testing

  * Cloud config within scope of change management

  * WAF (web app firewall) must auto-scale, embedded in workload or cloud-hosted

* Impact of cloud on app design and architecture:

  * Segregation by default

  * Immutable infra

  * Increased use of microservices

  * PaaS and serverless

* PaaS/Serverless and Security:

  * Provider takes on more security responsibilities

  * Communicating via API on provider's platform reduces network attack paths

  * Enables software-defined security

  * May enable event-driven security

* App Security recommendations:

  * Understand security capabilities of cloud providers

  * Build security into initial design process

  * Consider moving to continuous deployment and automating security into deployment pipeline

  * Threat modeling, SAST and DAST should be integrated

  * Understand new architectural options and requirements in cloud

  * Update security policies and standards

  * Integrate security testing into deployment process

  * Use software-defined security and event-driven security to automate security controls and detection of issues

  * Use different cloud environments to segregate management plane access

### Identity & Access Management (IAM) Definitions

* Entity - discrete types that will have identity (users, devices, organisations, etc.)

* Identity - unique expression of an entity within a given namespace

* Identifier - means by which an identity can be asserted

* Attributes - facets of an identity

* Persona - expression of an identity with attributes for context

* Role - to indicate a persona or subset

* Authentication - process of confirming an identity (MFA - multifactor authn)

* Access control - resisting access to a resource; access management is the process

* Authoritative source - root source for an identity

* Authorization - allowing an identity access

* Entitlement - mapping an identity to an authorization

* Federated identity management - process of asserting an identity across different systems

* Identity provider - trusted source of identity in federation

* Relying party - system that relies on identity assertion from identity provider

## Identity & Access Management (IAM) Standards

* IAM for cloud relies on federated identity due to required management of authentication and authorization between cloud consumer and provider.

* Some common IAM standards for cloud are SAML (Security Assertion Markup Language), OAuth, OpenID, XACML (eXtensible Access Control Markup Language) and SCIM.

### Identity & Access Management (IAM) in Practice

* Managing users and identities for cloud can follow two models:

  * Free form - multiple identity providers and service providers.

  * Hub & spoke - multiple providers, combined with a central broker proxy/repo

* Cloud providers need to support internal identities and federation; consumers need to determine where to manage identities and how to integrate with providers.

* Additional identity decisions include identity management, identity provisioning process, supporting multiple providers/platforms and deprovisioning.

* For authentication, MFA options include hard token, soft token, out-of-band password and biometrics.

* Shift from RBAC (role-based access controls) to ABAC (attribute-based access controls) in identity management is good as ABAC is far more granular and flexible.

* Identity management recommendations:

  * Organizations should develop a planned way for managing identities and authorizations with cloud services.

  * When connecting to external cloud providers, use federation to extend existing identity management.

  * Consider using identity brokers.

  * Cloud consumers are responsible for maintaining identity provider and defining identities & attributes.

  * Develop entitlement matrix for each cloud provider and project.

  * Translate entitlement matrices into technical policies.

<br>

## Cloud Security Operations

1. [Selecting a Cloud Provider](#selecting-a-cloud-provider)
2. [Incident Response](#incident-response)
3. [SECaaS Fundamentals](#secaas-fundamentals)
4. [SECaaS Categories](#secaas-categories)
5. [Domain 14 Considerations](#domain-14-considerations)

### Selecting a Cloud Provider

* Characteristics to look for in a cloud provider:

  * Compartmentalization of job roles

  * Well-defined security policies

  * Reviewable audits

  * Ability to inspect/audit provider

  * Well-defined contractual language

  * Well-defined BC/DR policy

  * Configuration management process

  * Patch management process

  * Robust, well-documented API

  * Security in development and operations process

  * Prioritization of security

* Documentation to look for from a cloud provider:

  * Scope and time

  * Service coverage

  * Audit firm history

* Critical capabilities in cloud providers (IaaS & PaaS):

  * API access & admin monitoring

  * Elasticity & autoscaling

  * APIs for all security features

  * Good SAML support

  * Multiple accounts or projects

  * SDN (Software-defined networking)

  * Region control

  * Infra templating/automation

* Critical capabilities in cloud providers (SaaS):

  * Robust external security & compliance assessments

  * Granular IAM entitlements

  * Monitoring & logging of admin activity

  * External log feeds

  * Strong internal controls to limit admin access

* CSA tools - CCM, CAIQ, CSA STAR, STARwatch

### Incident Response

* Likelihood of incidents change frequently with the environment, the metastructure is the key difference.

* IR (Incident Response) Lifecycle:

  * Preparation - understand data, SLAs, contracts; architect for faster detection, investigation and remediation

  * Detection & Analysis - depends on data availability; impacted by lack of transparency to provider's infra

  * Containment, Eradication & Recovery - start with metastructure; software-defined infra can help with containment

  * Post-Mortem - pay attention to data source, metastructure response and communications with cloud provider

* IR recommendations:

  * SLAs and setting expectations for customer and provider responsibilities

  * Clear communication

  * Cloud customers must embrace monitoring of cloud-based resources

  * Automation and orchestration can accelerate the response

  * Incident handling should be planned beforehand

  * SLA must guarantee support for incident handling

  * Regular testing should be done

### SECaaS Fundamentals

* SECaaS (Security as a Service) - security product or service, with cloud-based management data; this can secure data and systems in cloud, in trad networks or hybrid environments.

* SECaaS Characteristics:

  * Security products or services delivered as a cloud service

  * Meets NIST essential characteristics

* SECaaS potential benefits:

  * Cloud computing benefits

  * Staffing & expertise

  * Intelligence sharing

  * Deployment flexibility

  * Insulation of clients

  * Scaling & costs

* SECaaS potential concerns:

  * Lack of visibility

  * Regulation differences

  * Handling of regulated data

  * Data leakage

  * Changing providers

  * Migrating to SECaaS

* The cloud consumer can never outsource their accountability.

### SECaaS Categories

* IAM services:

  * Federated Identity Brokers
  * Strong Authentication
  * Cloud-based directories

* CASBs (Cloud Access Security Brokers) - can be cloud-hosted; used to manage SaaS apps

* Web Security Gateways - delivered via cloud by proxying web traffic to provider; policy rules and allowed time frames for web access also enforced; protective, detective and reactive control

* Email Security - filter inbound & outbound email to block spam, phishing, malware, etc.; protects from email floods

* Security assessment:

  * Traditional vulnerability
  * Application security
  * Cloud platform assessment

* Web Application Firewalls (WAFs)

* Encryption & key management:

  * Cloud-based key management
  * Encryption/decryption via API & encrypted connections

* SIEM (Security Information and Event Management) - aggregate log and event data from networks, apps, systems, etc.; provide alerts based on mutually agreed rule set

* BC/DR - using cloud service to back up internal controls; needs sync and clear demarcation of accountability

* Other categories include DDoS protection, Security management, endpoint security (IDS)

* SECaaS recommendations:

  * Understand security-specific needs for data handling, investigative and compliance support

  * Pay attention to handling of regulated data

  * Understand data retention needs

  * Ensure the SECaaS service is compatible with current and future plans

### Domain 14 Considerations

* Related technologies - key technologies interrelated with cloud computing; for example, big data, IoT, etc.

* Big Data - high volume, high velocity, high variety; distributed data collection, storage and processing.

* Big Data cloud security:

  * Know your platform

  * Secure the platform

  * Securing all the storage

  * Encryption key management (BYOK)

* IoT security priorities:

  * APIs and Device authentication/authorization

  * Data collection

  * Encrypted communications

  * Device patching and updating

* Mobile & Cloud:

  * Most mobile apps connect to cloud

  * Device registration, authentication and authorization

  * Application APIs can expose cloud deployment

* Serverless includes PaaS and FaaS; IAM and logging are key security issues for serverless apps; more security benefits due to higher responsibility of cloud provider.

