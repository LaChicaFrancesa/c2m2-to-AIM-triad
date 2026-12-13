# datos.py

import re

# Variable 1: Tus controles
raw_descripcion_c2m2 = {
'ASSET-1a':{
        "titulo": "IT and OT assets that are important to the delivery of the function are inventoried, at least in an ad hoc manner.",
        "aclaracion": """Assets derive their value and importance through their association with the aspects of the function’s operations that they support. Identifying and inventorying high-value IT and OT assets helps enable selection and application of appropriate controls. At MIL1, the inventory may be produced in an ad hoc manner. Organizations should consider the different kinds of IT and OT assets that may be within the scope of the self-evaluation, such as:
• virtualized assets
• regulated assets
• assets managed by a third party
• software
• bring your own device (BYOD) assets
• cloud assets (public, hybrid, or private service, software as a service, platform as a service, and infrastructure as a service, etc.)
• mobile assets
• field assets
• assets connected through different networks or communications technologies (e.g., telephone modem, cellular)
• network and communications assets
• backup, spare, and redundant assets, including dormant virtualized assets
• non-operational assets, assets undergoing repair, assets undergoing maintenance
• assets reliant on specific infrastructure such as wireless networks, positioning navigation and timing services, and the Global Position System
• assets that may be considered to be part of the Internet of things or industrial Internet of things
• assets that have the potential to be untracked, unclaimed, or otherwise overlooked, such as legacy assets, communications equipment, and assets supporting multiple groups

An inventory is not meant to imply that a single list is required; multiple repositories, documents, or systems may be used to accomplish this practice. Where appropriate, however, organizations should consider whether inventories may be consolidated to avoid potential risks related to managing multiple repositories."""
    },
'ASSET-1b':{
        "titulo": "The IT and OT asset inventory includes assets within the function that may be leveraged to achieve a threat objective.",
        "aclaracion": """Assets within the function are those that the organization considers as the potential target of the tactics or goals of a threat actor. When considering assets that should be given this designation it is helpful to consider assets that a threat actor might use to accomplish their end-goal, such as:

- public-facing assets that may serve as an initial access point
- individual assets that would allow lateral movement within an organization’s network
- assets with administrative rights that would enable privilege escalation

Note that identification of this set of assets should be based on an assessment of risk and could be informed by an understanding of the organization’s exposure to threats and vulnerabilities, to the extent that these are known.

A threat objective describes the potential action or tactic of a threat actor to achieve a particular outcome or goal by leveraging the assets within the function. The outcome or goal of the threat objective is to negatively impact the organization. Threat objective examples may include data manipulation, IP theft, damage to property, denial of control, loss of safety, or operational outage.

A threat profile for an asset may include one or more threat objectives which may change over time or in different situations.

Threat objectives are contextual to the organization and the assets within the function. For example, an organization that does not process confidential data may not be concerned about data theft but may be very concerned about an incident that causes an operational outage. Additionally, threat actors may leverage multiple tactics or techniques like those defined in the MITRE ATT&CK frameworks (for Enterprise or Industrial Control Systems) to achieve their goals.

Knowledge of potential threat actors, their threat objectives, and the tools and tactics they may use to achieve their goals should inform the identification of assets within the function."""
    },
'ASSET-1c':{
        "titulo": "Inventoried IT and OT assets are prioritized based on defined criteria that include importance to the delivery of the function.",
        "aclaracion": """
Prioritization of assets is important for many cybersecurity and operational activities, such as incident response, risk management,
threat management, and cybersecurity architecture planning. There are multiple approaches for asset prioritization: forced ranking
(sequential list), tiered ranking (e.g., all assets dealing with the flow of gas are tier 1, assets related to efficiency and monitoring are
tier 2, and non-critical functions such as public relations and marketing are tier 3). Tiers should be based on defined criteria, such as
importance of the asset to the function (e.g., safety, criticality of the asset to the delivery of the function, scarcity of the asset, how
dependent other assets are on this asset) or the sensitivity of the data stored or processed by the asset. Prioritizations should be
documented and ideally be agreed on by all involved stakeholders. They also should be communicated throughout the organization
for use in incident response, risk management, and other relevant activities. As an example, virtualized assets may present
increased risk due to issues such as asset sprawl and their unique characteristics (ease of capturing snapshots and storage of
dormant virtual machines as files) and thus may pose higher risk to the function. Whatever approach is used, the importance of the
asset to the delivery of the function should be one of the prioritization criteria used.
        """
    },
'ASSET-1d':{
    "titulo": "Prioritization criteria include consideration of the degree to which an asset within the function may be leveraged to achieve a threat objective.",
    "aclaracion": """The possibility of an asset being leveraged to achieve a threat objective is added to the criteria for prioritizing IT and OT assets. It is important to consider that a threat actor may have multiple objectives and that those objectives may change over time or in different situations. Including additional criteria beyond those that are used for assets that are important to the delivery of the function will enable a more comprehensive prioritization of the risks to, and impacts associated with, IT and OT assets."""
},
'ASSET-1e':{
    "titulo": "The IT and OT inventory includes attributes that support cybersecurity activities (for example, location, asset priority, asset owner, operating system and firmware versions)",
    "aclaracion": """Inventory attributes are details about assets that are included in asset inventories to enable management and consistent use of the assets. Including necessary information about assets to support cybersecurity program activities helps ensure that that information is available during periods of operational stress and does not have to be collected while in a state of crisis. For example, incident responders will be able to easily identify the priority, criticality, and location of machines that are affected by a bricking event and have to be replaced. Also, inventory attributes can be used to indicate aspects of assets that may require special attention or treatment, such as systems that use artificial intelligence or machine learning. Examples of potential inventory attributes include physical locations, network locations, importance to delivery of the function, impact if breached, end of life dates, end of support dates, operating system, firmware, versions."""
},
'ASSET-1f':{
    "titulo": "The IT and OT asset inventory is complete (the inventory includes all assets within the function)",
    "aclaracion": """This practice expands the inventory scope of ASSET-1a. Any IT and OT asset that is related to the delivery of the function should be identified and inventoried, along with its attributes. The relationship of assets to business functions should also be included to enable prioritization and development of protection and sustainment strategies. The implementation of the inventory should be proportional to the organization’s size, complexity, and risk. For example, for a small, low-complexity firm, a simple spreadsheet may be used for the inventory. For larger, more complex firms, more sophisticated methods such as dedicated asset inventory application are appropriate. Organizations may consider implementing tools for identifying what devices are connected to networks and identifying new unexpected connections.

Organizations should consider the different kinds of IT and OT assets that may be within the scope of the self-evaluation, such as:
• virtualized assets
• regulated assets
• assets managed by a third party
• bring your own device (BYOD) assets
• cloud assets (public, hybrid, or private service, software as a service, platform as a service, and infrastructure as a service, etc.)
• mobile assets
• field assets
• backup, spare, and redundant assets, including dormant virtualized assets
• assets reliant on specific infrastructure such as wireless networks, positioning navigation and timing services, and the Global Position System
• assets that may be considered to be part of the Internet of Things or Industrial Internet of Things

Inventory refers to a complete listing and is not meant to imply that a single list is required; multiple repositories, documents, or systems may be used to accomplish this practice. Where appropriate, however, organizations should consider whether inventories may be consolidated to avoid potential risks related to managing multiple repositories. Asset discovery technologies are increasing in capability and availability and may be leveraged to accomplish this practice."""
},
'ASSET-1g':{
    "titulo": "The IT and OT asset inventory is current, that is, it is updated periodically and according to defined triggers, such as system changes",
    "aclaracion": """The inventory of assets and significant components should be updated and maintained as assets change throughout their lifecycle to ensure the inventory is complete and accurate. Ensuring that the asset inventory is current might involve change management procedures that require inventory updates any time assets are swapped out or significantly altered. The organization might also conduct inventory reviews, both periodically (such as quarterly or yearly) and based on events (such as changes in organizational structure, major changes in technology infrastructure, and the acquisition and consolidation of another business). Organizations may consider implementing tools that may enable automated asset discovery and provide a more real-time understanding of inventories."""
},
'ASSET-1h':{
    "titulo": "Data is destroyed or securely removed from IT and OT assets prior to redeployment and at end of life",
    "aclaracion": """Data is permanently removed (that is, deleted in a way that makes data recovery impossible) from IT assets (computers, scanners, copiers, printers, etc.) and OT assets before they are reused or released for disposal. Selection of data removal and destruction techniques should be commensurate with the organization’s cybersecurity requirements. Data removal techniques, including clearing, purging, cryptographic erase, de-identification of personally identifiable information, and destruction, prevent the disclosure of information to unauthorized individuals when such media is reused. Destruction of data might also be achieved through destruction of the media on which it is stored (such as physical destruction of a hard drive). Assets such as mobile devices that are more likely to change location or ownership may require additional activities to ensure data is not accessed by unauthorized individuals. This may include full disk encryption of laptops or remote data removal for mobile devices. Additionally, consider assets that may be out of the direct control of the organization for maintenance, dormant virtual machines, virtual machine backups, and virtual machine snapshots, which may include sensitive data and should be destroyed when no longer needed."""
},
'ASSET-2a':{
    "titulo": "Information assets that are important to the delivery of the function (for example, SCADA set points and customer information) are inventoried, at least in an ad hoc manner",
    "aclaracion": """Assets derive their value and importance through their association with the aspects of the function’s operations that they support. Identifying and inventorying high-value information assets helps enable selection and application of appropriate controls. High-value assets may also include information assets that may create financial, regulatory, or liability risks, such as PII, sensitive operational information, and confidential business information. Organizations should consider the different kinds of IT and OT assets that may contain information that is important to the function, such as:
• virtualized assets (including dormant and backup assets)
• regulated assets
• cloud assets
• bring your own device (BYOD) assets
• field assets
• mobile assets

Organizations should also consider different potential sources of high value information, such as:
• information located off-premises
• stored or archived information
• backup data
• information managed by a third party
• information within different classification or sensitivity levels

At MIL1, the inventory may be produced in an ad hoc manner.

An inventory is not meant to imply that a single list is required; multiple repositories, documents, or systems may be used to accomplish this practice. Where appropriate, however, organizations should consider whether inventories may be consolidated to avoid potential risks related to managing multiple repositories."""
},
'ASSET-2b':{
    "titulo": "The information asset inventory includes information assets within the function that may be leveraged to achieve a threat objective",
    "aclaracion": """These are assets that may be used in the pursuit of the tactics or goals of a threat actor. It is important to consider that a threat actor may have multiple objectives and that those objectives may change over time or in different situations. Achievement of a threat objective may not cause immediate harm to an organization but would increase the likelihood of the realization of a cyber risk. Identification of assets within the function that may be leveraged to achieve a threat objective should focus on the techniques used by threat actors and the potential for those techniques to be applied to the organization’s assets. An example of assets within the function that may be leveraged to achieve a threat objective is information such as personally identifiable information that may cause harm to the organization or its stakeholders if lost, stolen, or disclosed.

Note that identification of this set of assets should be based on an assessment of risk."""
},
'ASSET-2c':{
    "titulo": "Inventoried information assets are categorized based on defined criteria that includes importance to the delivery of the function",
    "aclaracion": """Categorization of assets is important for many cybersecurity and operational activities, such as incident response, risk management, threat management, and cybersecurity architecture planning.

Information should be categorized according to its sensitivity, value, criticality, interdependencies with other assets, legal requirements, whether the data is collected by, held by, or shared with a third party, or other scheme, including any scheme that is required by regulation or other compliance factor. Categorization provides another level of important description to an information asset that may affect strategies to protect and sustain it.

These are examples of categorization schemes:
• Confidential, Secret, Top Secret
• Regulated, Unregulated, Public
• Restricted, Private, Public

Whatever scheme is used, the importance of the asset to the delivery of the function should be considered.

Additionally, when identifying categories, consider that many cybersecurity activities generate information assets that need to be protected, such as configuration baseline information, risk registers, and even asset inventories themselves."""
},
'ASSET-2d':{
    "titulo": "Categorization criteria include consideration of the degree to which an asset within the function may be leveraged to achieve a threat objective",
    "aclaracion": """The possibility of an asset within the function being leveraged to achieve a threat objective is added to the criteria used for categorizing information assets. Consideration for the way an asset may be utilized by a threat actor will enable a more comprehensive prioritization of the risks to, and impacts associated with, IT and OT assets. It is important to consider that a threat actor may have multiple objectives and that those objectives may change over time or in different situations."""
},
'ASSET-2e':{
    "titulo": "The information asset inventory includes attributes that support cybersecurity activities (for example, asset category, backup locations and frequencies, storage locations, asset owner, cybersecurity requirements)",
    "aclaracion": """Information asset inventory attributes are details about assets that are included in asset inventories to enable management and consistent use of the assets. Including necessary information about assets to support the cybersecurity program strategy helps ensure that that information is available during periods of operational stress and does not have to be collected while in a state of crisis. For example, response to and recovery from a cybersecurity incident may be expedited if the information asset inventory provides the location of backups for information assets that are important to the delivery of the function (e.g., SCADA set points). Additionally, organizations should consider the different kinds of assets that may be within the scope of the evaluation, such as virtualized assets, regulated assets, cloud assets, and mobile assets."""
},
'ASSET-2f':{
    "titulo": "The information asset inventory is complete (the inventory includes all assets within the function)",
    "aclaracion": """This practice expands the inventory scope of ASSET-2a. The level of detail at which information assets are documented in the inventory should be determined with consideration for the importance and sensitivity of the asset to the organization. In many cases, it may be beneficial to consolidate types of information assets into a single entry in the information asset inventory. For example, employee-created assets residing on individual workstations (such as files or databases) may not warrant separate entries in the information asset inventory, unless they have special or critical value to the delivery of the function. The relationship of assets to business functions should also be included to enable prioritization and development of protection and sustainment strategies. The implementation of the inventory should be proportional to the organization’s size, complexity, and risk. For example, for a small, low-complexity organization, a simple spreadsheet may be used for the inventory. For larger, more complex organizations, more sophisticated methods such as a dedicated asset inventory application is appropriate."""
},
'ASSET-2g':{
    "titulo": "The information asset inventory is current, that is, it is updated periodically and according to defined triggers, such as system changes",
    "aclaracion": """The inventory of information assets should be updated and maintained as assets change throughout their lifecycle to ensure the inventory is complete and accurate. Ensuring that the information asset inventory is current might involve change management procedures that require inventory updates any time assets are significantly altered. The organization might also conduct inventory reviews, both periodically (such as quarterly or yearly) and based on events (such as changes in organizational structure, major changes in critical systems, and the acquisition and consolidation of another business)."""
},
'ASSET-2h':{
    "titulo": "Information assets are sanitized or destroyed at end of life using techniques appropriate to their cybersecurity requirements",
    "aclaracion": """In this practice, sanitization refers to the removal of sensitive data from an asset in preparation for its reuse. For example, sanitization might involve removing customer-specific information from a slide presentation so that it can be used again. This should be completed in a manner that prevents the disclosure of information to unauthorized individuals when assets are reused.

By contrast, destruction refers to data removal so that it cannot be recovered. This involves permanent removal (that is, deletion in a way that makes recovery impossible, such as cryptographic erase, de-identification of personally identifiable information (PII), and destruction) from IT assets and OT assets when it is no longer needed. The organization must determine which end-of-life actions are appropriate for information assets and create procedures to ensure compliance with retention guidelines that establish when information assets should be retired. Procedures should include all possible locations where copies of the information might be stored, including system logs."""
},
'ASSET-3a':{
    "titulo": "Configuration baselines are established, at least in an ad hoc manner",
    "aclaracion": """Establishing a baseline for OT, IT, and information assets provides a foundation for managing the integrity of assets as they change over their lifecycle. Establishing point-in-time captures of assets (configuration items) ensures that these assets can be restored to an acceptable form when necessary—after a disruption, when an unauthorized modification has occurred, or under any circumstances where integrity is suspect and provides a level of control over changes that can potentially disrupt the assets’ support of organizational services.

Organizations may consider integrity checking mechanisms (manual or automatic) when performing point-in-time captures of assets and asset configurations. Using integrity checking mechanisms to verify point-in-time captures prior to restoration can help ensure they are viable and available.

Documented policies and procedures for the configuration or maintenance of baselines are not required to implement this practice."""
},
'ASSET-3b':{
    "titulo": "Configuration baselines are used to configure assets at deployment and restoration",
    "aclaracion": """The organization has procedures in place to ensure that established configuration baselines are applied to assets when they are deployed and restored. These baselines (also referred to as standard builds) support the deployment of assets in a controlled manner."""
},
'ASSET-3c':{
    "titulo": "Configuration baselines incorporate applicable requirements from the cybersecurity architecture (ARCHITECTURE-1f)",
    "aclaracion": """As part of the cybersecurity architecture, the organization selects and documents requirements for the appropriate level of confidentiality, integrity, and availability of IT, OT, and information assets. These requirements may then be used to drive the development of cybersecurity controls to be applied to assets and systems (such as configuration baselines, network protections, software security). Configuration baseline hardening guidelines, such as the Center for Internet Security Benchmarks or the Department of Defense Security Technical Implementation Guides (STIGs), may provide a starting point for selecting configuration settings that achieve cybersecurity architecture requirements."""
},
'ASSET-3d':{
    "titulo": "Configuration baselines are reviewed and updated periodically and according to defined triggers, such as system changes and changes to the cybersecurity architecture",
    "aclaracion": """The organization has a defined schedule for reviewing baselines regularly and updating them as needed to ensure they continue to reflect appropriate security and functional requirements."""
},
'ASSET-3e':{
    "titulo": "Asset configurations are monitored for consistency with baselines throughout the assets’ lifecycles",
    "aclaracion": """Organizations should monitor asset configurations to ensure that they continue to conform to baselines over time after their deployment. Monitoring for consistency can be done through automated means, such as using a scanning tool that compares the baselines of connected assets to established configuration baselines, or by conducting periodic audits of assets to determine whether unauthorized changes have been made. Tools can also be used to automatically revert assets to baselines.

Automated configuration management or monitoring tools may enable more efficient tracking of asset configurations. Tools that are able to span physical, virtual, mobile, hybrid, and other technology environments should be considered to help ensure adequate coverage of IT and OT assets. These tools may be optimized for specific products. When selecting automation tools, stakeholders with adequate training and experience should be engaged early and careful consideration should be given to ensuring the appropriate fit between automation tools and the products they are intended to integrate with.

Data integrity tools (such as cryptographic checksums) may help in the detection of unauthorized changes to configuration settings, especially when managing virtualized assets. As an example of this, an organization may implement file integrity checks for virtualization platforms to be performed upon boot up and confirm that no unauthorized changes have occurred."""
},
'ASSET-4a':{
    "titulo": "Changes to assets are evaluated and approved before being implemented, at least in an ad hoc manner",
    "aclaracion": """All proposed changes to inventoried assets are evaluated to understand their priority, benefits, risks, and impacts to functionality and security on the functions they support. Consider that these may differ across different kinds of IT, OT and information assets, such as virtualized assets, regulated assets, assets managed by a third party, bring your own device (BYOD) assets, cloud assets, mobile assets, field assets, assets reliant on specific infrastructure such as wireless networks or the Global Position System, and assets that may be considered to be part of the Internet of Things or Industrial Internet of Things."""
},
'ASSET-4b':{
    "titulo": "Changes to assets are documented, at least in an ad hoc manner",
    "aclaracion": """Any changes made to an inventoried asset are captured in a format that can be easily referenced during troubleshooting or incident response activities. Changes may include the alteration of settings such as routing and port configurations in network devices, the addition or removal of components, and modification of access privileges. Some of the attributes that should be captured include date and time of the change, who made the change, the assets affected by the change, and a description of any risks associated with the change."""
},
'ASSET-4c':{
    "titulo": "Documentation requirements for asset changes are established and maintained",
    "aclaracion": """The organization should define the required information that should be documented when performing changes to IT and OT assets. The requirements should consider what information may be necessary for activities such as troubleshooting or incident response. Additionally, the organization should consider the maintenance of these requirements based on changes to the operating environment."""
},
'ASSET-4d':{
    "titulo": "Changes to higher priority assets are tested prior to being deployed",
    "aclaracion": """Changes to assets should be tested to ensure continuity of the assets and functions they affect prior to implementing the changes across the enterprise. When possible, testing of proposed changes should be conducted in a test environment or a low-risk production environment. Testing may include stress testing, confirmation that changes were implemented, operability, and load testing. Additionally, organizations may consider whether controls preventing unauthorized changes are necessary for specific types of assets. For example, digital or hardware programming switches should be placed in a mode that does not allow programming during routine operations."""
},
'ASSET-4e':{
    "titulo": "Changes and updates are implemented in a secure manner",
    "aclaracion": """Procedures and tools used to update assets should incorporate appropriate controls to ensure that unintentional or intentional vulnerabilities or misconfigurations are not introduced as part of asset change processes. This may include use of secure communications protocols, verification methods, such as digital signatures, or other controls."""
},
'ASSET-4f':{
    "titulo": "The capability to reverse changes is established and maintained for assets that are important to the delivery of the function",
    "aclaracion": """This practice describes the development of an ability to roll back changes after they have been applied. This may be achieved through manual or automated methods. This enables an organization to revert to a known good state in the event that a change creates unforeseen or unintended operational or security consequences that cannot be addressed through other means."""
},
'ASSET-4g':{
    "titulo": "Change management practices address the full lifecycle of assets (for example, acquisition, deployment, operation, retirement)",
    "aclaracion": """Organizational and operational conditions are continually changing, resulting in changes to staff, to the content and use of data, to technology, and so on. These changes can impact important assets throughout their lifecycles. Change management practices should not be limited to changes to operationally deployed assets but should encompass all phases of the lifecycle, including acquisition, deployment, and retirement.

To this end, the organization must define and manage the process for keeping the asset inventory current and ensure that changes to the inventory do not result in gaps in strategies for protecting and sustaining assets. Also, the organization must actively monitor for changes that significantly alter assets, identify new assets, and call for the retirement of assets for which there is no longer a need or whose relative value has been reduced.

Consider that different types of technologies (such as virtualized assets and cloud assets) may have unique lifecycle stages and other distinctive aspects that impact how change management should be implemented."""
},
'ASSET-4h':{
    "titulo": "Changes to higher priority assets are tested for cybersecurity impact prior to being deployed",
    "aclaracion": """Changes to an asset used in multiple services can meet an immediate need but cause a problem in other applications. Changes should be evaluated in a test environment to identify any impact of the proposed change on other assets and systems. Cybersecurity impact might include any effect on availability of an asset to authorized users, any weakening of protections, or unintended alterations of access control lists. For example, if a vendor pushes a new version of an operating system, the new OS should be tested in a controlled environment to determine whether any applications or services would be affected."""
},
'ASSET-4i':{
    "titulo": "Change logs include information about modifications that impact the cybersecurity requirements of assets",
    "aclaracion": """If tests for cybersecurity impact prior to deploying asset changes reveal that cybersecurity requirements (confidentiality, integrity, and availability) will be affected, those impacts should be described in change logs when the assets are changed. For example, if IP addressing schemes are changed within a network appliance, the change log should say something about how the availability of connected devices might be affected."""
},
'ASSET-5a':{
    "titulo": "Documented procedures are established, followed, and maintained for activities in the ASSET domain",
    "aclaracion": """The activities in the ASSET domain are formally documented in some way (such as standard operating procedures, process flow diagrams, RACI charts, and swim lane diagrams). The activities are intentionally designed or described to serve the organization rather than being ad hoc. Documenting procedures helps ensure that they are repeatable and produce expected outcomes. The level of detail included in documentation should be a sufficient to enable consistent performance of domain activities by different people and new employees assuming relevant domain experience and sufficient on-board training.

Also, procedure documentation is made available to and is used by relevant personnel. The documentation is updated as needed to reflect changes in the organizational or operational environment. Additionally, organizations may consider including exceptions processes in documented procedures to ensure that the organization reacts appropriately to unexpected events or situations."""
},
'ASSET-5b':{
    "titulo": "Adequate resources (people, funding, and tools) are provided to support activities in the ASSET domain",
    "aclaracion": """When determining the adequacy of resources, it may help to consider whether there are any ASSET domain activities not currently being performed that the organization would perform if it had additional people, funding, or tools. An additional consideration may be whether the organization has implemented all practices it has targeted for implementation and whether additional resources are necessary to address potential gaps.

Adequate resources are provided in the form of people, funding, and tools to ensure that ASSET domain practices can be performed as intended. The performance of this practice can be evaluated by determining whether any desired practices have not been implemented due to a shortage of resources.

These are examples of people involved in ASSET domain activities:
• staff responsible for developing and maintaining the asset inventory, including inventory attributes
• staff responsible for configuration management and change management of assets
• owners and custodians of assets

These are examples of tools that might be used in ASSET domain activities:
• asset inventory database management systems
• asset change management software, such as IT automation and orchestration tools for improving the efficiency and consistency of change management activities

Adequacy of resources should be determined on an ongoing basis through regular reviews of the domain program and reviews of domain resources in budgeting activities. It is a common point of concern that there is not enough time to complete cybersecurity program activities. This is addressed primarily through increasing staff and secondarily through increasing funding and tools.

When determining the adequacy of staff, also consider whether the cybersecurity program has sufficient capacity so that the individuals that make up the program can regularly attend training, implement and maintain tools, and respond to incidents while conducting day-to-day operations and meeting the cybersecurity objectives of the organization."""
},
'ASSET-5c':{
    "titulo": "Up-to-date policies or other organizational directives define requirements for activities in the ASSET domain",
    "aclaracion": """Activities in the ASSET domain receive documented guidance and direction from the organization in the form of policies or similar directives. Strategic business objectives drive the development of documented policies or other organizational directives to ensure activities support the accomplishment of the organization’s mission.

Policies or other organizational directives for the ASSET domain may contain:
• responsibility, authority, and ownership for performing ASSET domain activities, including collecting and documenting asset inventory information
• guidance on asset inventory updating, reconciliation, and change control
• procedures, standards and guidelines for documenting inventory attributes
• responsibility, authority, and mechanisms for protecting information generated in ASSET domain activities (such as inventory information and configuration baseline information) from unauthorized access or dissemination
• requirements for the frequency of inventory updates
• procedures for measuring adherence to policy, exceptions granted, and policy violations"""
},
'ASSET-5d':{
    "titulo": "Responsibility, accountability, and authority for the performance of activities in the ASSET domain are assigned to personnel",
    "aclaracion": """The intent of this practice is that specific people (or people in specific roles) are held accountable for ensuring the achievement of expected results of ASSET domain activities and that they are given the appropriate authority to act and to perform their assigned responsibilities.

These are examples of how to formalize responsibility and authority for ASSET domain activities:
• defining roles and responsibilities in policies (see ASSET-5c)
• developing position descriptions and conducting associated performance management activities
• including process tasks and responsibility for these tasks in position descriptions
• developing and implementing contractual instruments (including service level agreements) with external entities to establish responsibility and authority for performing ASSET domain tasks on outsourced functions
• including ASSET domain tasks in measuring performance of external entities against contractual instruments

Additionally, consider how the knowledge developed by personnel within this domain should be managed and shared. This includes determining what processes and tools should be used for knowledge sharing and identifying who will be responsible for making the best use of internal knowledge."""
},
'ASSET-5e':{
    "titulo": "Personnel performing activities in the ASSET domain have the skills and knowledge needed to perform their assigned responsibilities",
    "aclaracion": """The organization must identify the skills and knowledge needed to perform ASSET domain activities and identify skill and knowledge gaps in existing personnel. The organization can address gaps either by hiring qualified personnel or training existing personnel. It is important to note that managing and securing many technologies (such as virtualized or cloud-based environments) require specific training in specialized equipment and practices. Care should be taken to ensure that the level of skills and knowledge of personnel managing and securing specialized technologies is commensurate with the importance of and risk posed by those technologies.

Additionally, skill and knowledge assessments should be repeated as operational environments change over time.

For example, in the ASSET domain, skills and knowledge are needed for
• developing criteria to use in prioritizing IT and OT assets
• categorizing information assets
• establishing, implementing, and maintaining asset inventories

Additionally, consider how the knowledge developed by personnel within this domain should be managed and shared. This includes determining what processes and tools should be used for knowledge sharing and identifying who will be responsible for making the best use of internal knowledge."""
},
'ASSET-5f':{
    "titulo": "The effectiveness of activities in the ASSET domain is evaluated and tracked",
    "aclaracion": """The organization should measure the performance of ASSET activities to ensure they are being performed as described in plans, policies, and procedures for the ASSET domain. Appropriate metrics should be developed and collected to detect deviations in performance and measure the extent to which ASSET domain activities are achieving their intended purpose."""
},}

raw_descripcion_c2m2.update({
        'THREAT-1a':{
    "titulo": "Information sources to support cybersecurity vulnerability discovery are identified, at least in an ad hoc manner.",
    "aclaracion": """Information about potential vulnerabilities is available from a wide variety of internal and external sources, such as CISA, appropriate ISACs, industry associations, vendors, federal briefings, and internal assessments. Internal sources typically provide information about vulnerabilities that are unique to the organization and range across all asset types. These sources may provide information about vulnerabilities that the organization has observed or that have been exploited, resulting in disruption to the organization. External or public sources typically provide information that is focused on common technologies that are used by a wide range of organizations.

Vulnerabilities in the traditional sense include software bugs, omission errors, poor code construction, poor configuration, or processing failures. However, other risk exposures can create vulnerabilities that should be identified, processed, and responded to in a similar manner as vulnerabilities that are, for example, reported by software vendors or included in vulnerability catalogs. These types of vulnerabilities might include poor process performance, insider threats, and internal audit findings. These types of vulnerabilities should be included when considering identification of sources for vulnerability discovery.

The identified sources of vulnerability information should align with the organization’s vulnerability identification and analysis needs."""
},
        'THREAT-1b':{
    "titulo": "Cybersecurity vulnerability information is gathered and interpreted for the function, at least in an ad hoc manner.",
    "aclaracion": """The organization should have a process for collecting, cataloging, and filtering vulnerability information from identified sources to separate out information that is relevant to the function."""
},
        'THREAT-1c':{
    "titulo": "Cybersecurity vulnerability assessments are performed, at least in an ad hoc manner.",
    "aclaracion": """There are many types of assessment techniques that an enterprise can use to discover vulnerabilities, such as internal vulnerability audits and assessments, external-entity assessments, penetration tests, software-based scans, and reviewing the results of internal and external audits. Vulnerabilities can also be discovered from review and capture from the organization’s standard list of sources of vulnerability information."""
},
        'THREAT-1d':{
    "titulo": "Cybersecurity vulnerabilities that are relevant to the delivery of the function are mitigated, at least in an ad hoc manner.",
    "aclaracion": """The organization responds to vulnerabilities identified by credible information sources (e.g., government agencies, the software vendor) and takes steps to mitigate those vulnerabilities if they may affect the delivery of services. Vulnerability announcements may include criticality ratings (such as high, medium, low). These should be considered in the context of the overall environment. Even low-scoring vulnerabilities may be relevant and have a significant potential impact when assessed against your IT or OT environment. Response might involve, for example, implementing mitigating controls, applying cybersecurity patches, or tracking patching levels and operating system versions of devices. Advanced cybersecurity techniques such as threat hunting and active defense can provide in-depth information about the IT and OT environment that supports the determination of the relevance of a vulnerability to the organization. It is important to note that implementation of new compensating controls may require allocation of additional resources, such as people, funding, and tools, beyond the current cybersecurity program budget."""
},
        'THREAT-1e':{
    "titulo": "Cybersecurity vulnerability information sources that collectively address higher priority assets are monitored.",
    "aclaracion": """Vulnerability information sources are evaluated to determine the extent to which they provide information on important assets. Sources providing the most utility and value should be prioritized for increased monitoring and review. The organization should identify additional vulnerability information sources if it determines that existing sources are not providing adequate information for any key assets."""
},
        'THREAT-1f':{
    "titulo": "Cybersecurity vulnerability assessments are performed periodically and according to defined triggers, such as system changes and external events.",
    "aclaracion": """The organization uses established, documented, and structured vulnerability assessment methods to identify known vulnerabilities (that is, vulnerabilities that have been identified by external entities and published in information sources) as well as other potential weaknesses that may be exploited by an adversary. These assessments can be conducted by internal staff or by a third-party entity. Consideration should be given to the perspective of a potential internal or external threat actor. This may aid in identifying potential threat vectors that would otherwise go unnoticed. The organization must decide the appropriate time intervals that it will use to repeat assessments to ensure that it has the most current and accurate vulnerability information."""
},
        'THREAT-1g':{
    "titulo": "Identified cybersecurity vulnerabilities are analyzed and prioritized, and are addressed accordingly.",
    "aclaracion": """Vulnerabilities may exist in all types of IT and OT assets, including operating systems, application software, firmware, network devices, mobile devices, IoT devices, and assets residing in the cloud.

Organizations may improve vulnerability management effectiveness through analysis and prioritization. Analysis can aid prioritization in several ways, such as helping to identify the potential impact a vulnerability could have on an organization’s security posture. There are several factors important to determining the potential impact of a vulnerability. The attributes of the vulnerability—what it can do, how it is exploited, the potential effects, and the potentially affected assets—should be carefully considered. Additionally, the individual characteristics of the IT and OT environment, the cybersecurity controls in place, and externally determined impact valuation such as NIST National Vulnerability Database (NVD) Common Vulnerability Scoring System (CVSS) scores should also be considered.

Based on the results of analysis, an organization can then prioritize identified vulnerabilities for further action. Activities performed to address vulnerabilities may include implementing software, system, or firmware patches; developing and implementing operational workarounds or other mitigating controls; and developing and implementing new continuity plans or updating existing plans."""
},
        'THREAT-1h':{
    "titulo": "Operational impact to the function is evaluated prior to deploying patches or other mitigations.",
    "aclaracion": """Proposed patches, particularly those that affect critical assets, should be tested for operational impact prior to installation. Testing patches may help to identify unanticipated effects on the asset or other integrated assets. Organizations may decide to test patches in a test environment when feasible or on a limited number of non-critical production systems prior to enterprise-wide implementation."""
},
        'THREAT-1i':{
    "titulo": "Information on discovered cybersecurity vulnerabilities is shared with organization-defined stakeholders.",
    "aclaracion": """As cybersecurity vulnerabilities are discovered through vulnerability information sources and assessments, information about vulnerabilities that would be important to relevant stakeholders should be shared with them."""
},
        'THREAT-1j':{
    "titulo": "Cybersecurity vulnerability information sources that collectively address all IT and OT assets within the function are monitored.",
    "aclaracion": """Vulnerability information sources should be evaluated to determine the extent to which they provide information for all IT and OT assets within the function. Sources addressing higher priority assets and those deemed of a higher importance may be prioritized for increased monitoring and review."""
},
        'THREAT-1k':{
    "titulo": "Cybersecurity vulnerability assessments are performed by parties that are independent of the operations of the function.",
    "aclaracion": """In addition to vulnerability assessments that are conducted internally, the organization should periodically have external parties conduct assessments in order to obtain a completely objective perspective. The assessors should be external to the function’s operations but not necessarily external to the organization."""
},
        'THREAT-1l':{
    "titulo": "Vulnerability monitoring activities include review to confirm that actions taken in response to cybersecurity vulnerabilities were effective.",
    "aclaracion": """After a response has been made to address a vulnerability (such as deployment of patches), monitoring is conducted to make sure that the response has been effective. Methods to confirm effectiveness will vary depending on resources available to the cybersecurity program and the type of treatment chosen for a vulnerability. For example, if an operating system vendor has disclosed the presence of a vulnerability the organization may choose to remediate the vulnerability and apply a patch. Afterward, a vulnerability scan could be used to confirm that the vulnerability has been resolved on affected systems. Advanced cybersecurity techniques such as threat hunting and active defense also can be used as methods of verification."""
},
        'THREAT-1m':{
    "titulo": "Mechanisms are established and maintained to receive and respond to reports from the public or external parties of potential vulnerabilities related to the organization’s IT and OT assets, such as public-facing websites or mobile applications.",
    "aclaracion": """In the event that an individual external to the organization identifies a vulnerability in an IT or OT asset within the organization, it would be beneficial for the organization to be notified. Development of a process that integrates with existing vulnerability management activities would better enable the cybersecurity program in the identification of vulnerabilities. This mechanism should enable the organization to receive communications and take necessary action (e.g., analysis and testing to verify a reported vulnerability exists). The implemented mechanism should complement current vulnerability management activities and organizations should consider if the mechanism would necessitate additional resources. For example, if a bug in a website allows an attacker to access unauthorized information, the individual who discovered the vulnerability sends an email to a specified email address with details about the vulnerability. This capability may be implemented in a variety of ways, such as setting up a web form, a dedicated email address, or through a third-party service."""
},
        'THREAT-2a':{
    "titulo": "Internal and external information sources to support threat management activities are identified, at least in an ad hoc manner.",
    "aclaracion": """The organization should periodically survey information sources (such as CISA, appropriate ISACs, industry associations, vendors, and federal briefings) to determine their relevance and value in providing threat information. Some analysis may first be necessary to determine what information is most relevant for supporting threat management activities. Additionally, threats affecting similar industry sectors may be relevant to the function and should be considered accordingly."""
},
        'THREAT-2b':{
    "titulo": "Information about cybersecurity threats is gathered and interpreted for the function, at least in an ad hoc manner.",
    "aclaracion": """Threat identification and response begins with collecting useful threat information from reliable sources and determining whether and how that information is relevant in the context of the organization and function. Collection and review of threat information can be done by internal staff, provided as a service through a vendor, or a combination of both. Sources of threat information should address the different kinds of IT, OT, and information assets that are important to the delivery of the function."""
},
        'THREAT-2c':{
    "titulo": "Threat objectives for the function are identified, at least in an ad hoc manner.",
    "aclaracion": """Threat objectives are the potential outcomes of threat actor activities that are of concern because they would have negative impacts on the organization. For example, an organization that does not process confidential data may not be concerned about data theft but may be very concerned about an incident that causes an operational outage. Threat actors may leverage multiple tactics or techniques like those defined in the MITRE ATT&CK frameworks (for Enterprise or Industrial Control Systems) to achieve their goals. Threat objective examples may include data manipulation, IP Theft, damage to property, denial of control, loss of safety, or operational outage."""
},
        'THREAT-2d':{
    "titulo": "Threats that are relevant to the delivery of the function are addressed, at least in an ad hoc manner.",
    "aclaracion": """The organization responds to threats identified through the collection and analysis of threat information when they are determined to have the potential to adversely affect the function. Relevant threats are those that have the means, motive, and opportunity to affect the delivery of services. Threat response might involve, for example, implementing mitigating controls or monitoring threat status."""
},
        'THREAT-2e':{
    "titulo": "A threat profile for the function is established that includes threat objectives and additional threat characteristics (for example, threat actor types, motives, capabilities, and targets)",
    "aclaracion": """The threat profile can be built from information about threats from reliable sources, both internal (such as results of threat assessments) and external (such as E-ISAC, CISA Central, and government briefings). The threat profile can be used to guide the identification and description of specific threats and can be used as input in the risk analysis process described in the Risk Management domain and in situational awareness activities described in the Situational Awareness domain.

A threat profile may also help to guide identification of assets within the function that may be leveraged to achieve a threat objective as described in the Asset, Change, and Configuration Management domain. Development of a threat profile could occur prior to completion of a self-evaluation or following the completion of a self-evaluation as an activity identified as part of gap analysis and remediation."""
},
        'THREAT-2f':{
    "titulo": "Threat information sources that collectively address all components of the threat profile are prioritized and monitored",
    "aclaracion": """Threat information sources are evaluated to determine the extent to which they provide information needed in the threat profile. Sources of greater value are prioritized for increased monitoring and greater scrutiny. Sources that do not contribute to addressing components of the threat profile either are eliminated or are given less attention."""
},
        'THREAT-2g':{
    "titulo": "Identified threats are analyzed and prioritized and are addressed accordingly",
    "aclaracion": """Threats must be evaluated to determine which warrant the most and the timeliest attention based on their likely intent, capability, target, and potential to adversely impact the function as described in the threat profile.

Threats should be addressed in order of priority to facilitate an effective response. Actions taken may be to analyze the threat to further understand potential impact, implement controls to mitigate the risk associated with the threat, or to adjust monitoring activities to look for indicators of the threat."""
},
        'THREAT-2h':{
    "titulo": "Threat information is exchanged with stakeholders (for example, executives, operations staff, government, connected organizations, vendors, sector organizations, regulators, Information Sharing and Analysis Centers [ISACs])",
    "aclaracion": """Identify what types of threat information you are either willing to and permitted to share or are obligated to report and set up relationships and communications processes to share that information with others. Information sharing activities should adhere to your legal and regulatory requirements.

For threat information sharing to be efficient and meaningful, some analysis should be done to ensure that all relevant stakeholders have been identified and are being involved appropriately in threat management activities. A stakeholder mapping technique might aid in accomplishing this."""
},
        'THREAT-2i':{
    "titulo": "The threat profile for the function is updated periodically and according to defined triggers, such as system changes and external events",
    "aclaracion": """The organization should define a schedule for reviewing and updating the established threat profile for the function to ensure that the likely intent, capability, and target of threats currently defined are still accurate and relevant and to add any new threats that have been identified. Given that new threats emerge daily, organizations should consider dedicating resources toward continuous review of threat information and updating of the threat profile if feasible."""
},
        'THREAT-2j':{
    "titulo": "Threat monitoring and response activities leverage and trigger predefined states of operation (SITUATION-3g)",
    "aclaracion": """Predefined states of operation are distinct operating modes (which typically include specific IT and OT configurations as well as alternate or modified procedures) that have been designed and implemented for the function and can be invoked by a manual or automated process in response to an event, a changing risk environment, or other sensory and awareness data to provide greater safety, resilience, reliability, and/or cybersecurity.

For example, an ISAC publishes a bulletin notifying its members of a successful campaign targeting peer organizations that exploits a previously unknown vulnerability to a technology that is critical to the delivery of the organization’s function. Based on this information, existing controls, and risk posture, the organization deems the threat relevant. It invokes a decision process that results in declaration of a high-security operating state that trades off efficiency and ease of use in favor of increased security by blocking remote access and requiring a higher level of authentication and authorization for certain commands. On-going monitoring of internal systems and the threat environment is employed to determine when to return to the normal state of operation."""
},
        'THREAT-2k':{
    "titulo": "Secure, near-real-time methods are used for receiving and sharing threat information to enable rapid analysis and action",
    "aclaracion": """Integrating a system of potentially diverse cybersecurity products into a responsive and resilient detection, analysis, response, and information sharing platform requires leveraging cybersecurity automation standards. These systems are intended to ease the burden on analysts by ingesting and enriching data and, in some cases, automatically taking action in response to malicious indicators. Ensuring that components of a larger cybersecurity system share a common taxonomy (e.g., Structured Threat Information Expression (STIX), Trusted Automated Exchange of Indicator Information (TAXII)) and are designed to securely accept, process, and distribute data from a variety of sources and vendors is key to developing a successful cybersecurity platform."""
},
        'THREAT-3a':{
    "titulo": "Documented procedures are established, followed, and maintained for activities in the THREAT domain",
    "aclaracion": """The activities in the THREAT domain are formally documented in some way (such as standard operating procedures, process flow diagrams, RACI charts, and swim lane diagrams). The activities are intentionally designed or described to serve the organization rather than being ad hoc. Documenting procedures helps ensure that they are repeatable and produce expected outcomes. The level of detail included in documentation should be a sufficient to enable consistent performance of domain activities by different people and new employees assuming relevant domain experience and sufficient on-board training."""
},
        'THREAT-3b':{
    "titulo": "Adequate resources (people, funding, and tools) are provided to support activities in the THREAT domain",
    "aclaracion": """When determining the adequacy of resources, it may help to consider whether there are any THREAT domain activities not currently being performed that the organization would perform if it had additional people, funding, or tools. An additional consideration may be whether the organization has implemented all practices it has targeted for implementation and whether additional resources are necessary to address potential gaps.

Adequate resources are provided in the form of people, funding, and tools to ensure that THREAT domain practices can be performed as intended. The performance of this practice can be evaluated by determining whether any desired practices have not been implemented due to a shortage of resources.

These are examples of people involved in THREAT domain activities:
• staff responsible for collection and analysis of threat information
• staff responsible for developing threat profiles
• staff responsible for performing vulnerability assessments

These are examples of tools that might be used in THREAT domain activities:
• techniques and tools for creating threat profiles
• tools for performing vulnerability assessments
• vulnerability databases

Adequacy of resources should be determined on an ongoing basis through regular reviews of the domain program and reviews of domain resources in budgeting activities. It is a common point of concern that there is not enough time to complete cybersecurity program activities. This is addressed primarily through increasing staff and secondarily through increasing funding and tools.

When determining the adequacy of staff, also consider whether the cybersecurity program has sufficient capacity so that the individuals that make up the program can regularly attend training, implement and maintain tools, and respond to incidents while conducting day-to-day operations and meeting the cybersecurity objectives of the organization."""
},
        'THREAT-3c':{
    "titulo": "Up-to-date policies or other organizational directives define requirements for activities in the THREAT domain",
    "aclaracion": """Activities in the THREAT domain receive documented guidance and direction from the organization in the form of policies or similar directives. Strategic business objectives drive the development of documented policies or other organizational directives to ensure activities support the accomplishment of the organization’s mission.

Policies or other organizational directives for THREAT domain activities may contain
• responsibility, authority, and ownership for performing THREAT activities
• procedures, standards, and guidelines for collecting and analyzing threat information and creating threat profiles
• lists of individuals and organizations to whom cybersecurity threat information is provided
• guidelines about what cybersecurity threat information can be or must be provided to those individuals and organizations
• requirements for the frequency of updating threat profiles
• guidelines for addressing vulnerabilities
• requirements for the frequency of performing vulnerability assessments
• methods for measuring adherence to policy, exceptions granted, and policy violations
• procedures for the granting and management of exceptions"""
},
        'THREAT-3d':{
    "titulo": "Responsibility, accountability, and authority for the performance of activities in the THREAT domain are assigned to personnel",
    "aclaracion": """The intent of this practice is that specific people (or people in specific roles) are held accountable for ensuring the achievement of expected results of THREAT domain activities and that they are given the appropriate authority to act and to perform their assigned responsibilities.

These are examples of how to formalize responsibility and authority for THREAT domain activities:
• defining roles and responsibilities in policies (see THREAT-3c)
• defining roles and responsibilities that are filled by third party personnel, such as cloud service providers (CSP)
• developing position descriptions and conducting associated performance management activities
• including process tasks and responsibility for these tasks in position descriptions
• developing and implementing contractual instruments (including service level agreements) with external entities to establish responsibility and authority for performing THREAT domain tasks on outsourced functions
• including THREAT domain tasks in measuring performance of external entities against contractual instruments

Additionally, consider how the knowledge developed by personnel within this domain should be managed and shared. This includes determining what processes and tools should be used for knowledge sharing and identifying who will be responsible for making the best use of internal knowledge."""
},
        'THREAT-3e':{
    "titulo": "Personnel performing activities in the THREAT domain have the skills and knowledge needed to perform their assigned responsibilities",
    "aclaracion": """The organization must identify the skills and knowledge needed to perform THREAT domain activities and identify skill and knowledge gaps in existing personnel. The organization can address gaps either by hiring qualified personnel or training existing personnel. It is important to note that managing and securing many technologies (such as virtualized or cloud-based environments) require specific training in specialized equipment and practices. Care should be taken to ensure that the level of skills and knowledge of personnel managing and securing specialized technologies is commensurate with the importance of and risk posed by those technologies.

Additionally, skill and knowledge assessments should be repeated as operational environments change over time.

For example, in the THREAT domain, skills and knowledge are needed for
• tools, techniques, and methods used to collect and analyze threat information
• developing threat profiles
• conducting vulnerability assessments
• evaluating operational impact prior to deploying patches
• interpreting vulnerability information and representing it in ways that are meaningful and appropriate for function stakeholders

Additionally, consider how the knowledge developed by personnel within this domain should be managed and shared. This includes determining what processes and tools should be used for knowledge sharing and identifying who will be responsible for making the best use of internal knowledge."""
},
        'THREAT-3f':{
    "titulo": "The effectiveness of activities in the THREAT domain is evaluated and tracked",
    "aclaracion": """The organization should measure the performance of THREAT activities to ensure they are being performed as described in plans, policies, and procedures for the THREAT domain. Appropriate metrics should be developed and collected to detect deviations in performance and measure the extent to which THREAT domain activities are achieving their intended purpose."""
},})

raw_descripcion_c2m2.update({
        'RISK-1a':{
    "titulo": "The organization has a strategy for cyber risk management, which may be developed and managed in an ad hoc manner",
    "aclaracion": """The organization develops, implements, and maintains a cybersecurity risk management strategy that, in its simplest form, includes a list of cyber risk management objectives and related actions, activities, and tasks and a plan to implement them.

For a C2M2-based program, areas of activity in the strategy could align with objectives in the C2M2 RISK domain and their associated practices. For example, the strategy may include important information about the organization’s processes for identifying, analyzing, and responding to cyber risks. Further detail may include the high-level categories into which risks are consolidated, criteria for determining cyber risk priority, and a summary of risk response techniques to be applied to risks, and is the assignment of responsibility for implementation of the strategy."""
},
        'RISK-1b':{
    "titulo": "A strategy for cyber risk management is established and maintained in alignment with the organization’s cybersecurity program strategy (PROGRAM-1b) and enterprise architecture",
    "aclaracion": """The risk management strategy is kept current and relevant. A risk management strategy focused on mitigating risks of procured software, for example, will likely be out of step with a cybersecurity program goal of increasing internally developed software and an enterprise architecture goal implementing a secure development process."""
},
        'RISK-1c':{
    "titulo": "The cyber risk management program is established and maintained to perform cyber risk management activities according to the cyber risk management strategy",
    "aclaracion": """The cyber risk management program is typically responsible for ensuring that the cyber risk management objectives as documented in the cyber risk management program strategy are achieved. For example, the cyber risk management program includes activities to ensure that the organization identifies, analyzes, and responds to cyber risks."""
},
        'RISK-1d':{
    "titulo": "Information from RISK domain activities is communicated to relevant stakeholders",
    "aclaracion": """The risk management program has procedures that define criteria such as the types of information that should be communicated to stakeholders, methods of communication, and triggers that would require escalation. As the organization identifies, analyzes, and responds to risks, stakeholders should receive updated information on the status of risks. These stakeholders may be internal or external to the organization."""
},
        'RISK-1e':{
    "titulo": "Governance for the cyber risk management program is established and maintained",
    "aclaracion": """The organization may establish a higher-level risk officer position that provides oversight of risk management or assign the responsibility to someone with sufficient authority in the organization. The officer would be responsible for sponsoring and providing oversight of the policies and procedures for cyber risk management activities. Other responsibilities may include ensuring feedback loops are in place to evaluate the performance of activities or providing reporting to high-level managers on adherence to compliance obligations."""
},
        'RISK-1f':{
    "titulo": "Senior management sponsorship for the cyber risk management program is visible and active",
    "aclaracion": """Visible and active sponsorship by senior management might include regular communications by senior management about the importance and value of the cyber risk program, organizational support for establishing and implementing governance for managing cyber risk, and funding awards and recognition programs for staff who make significant contributions toward achieving cybersecurity objectives."""
},
        'RISK-1g':{
    "titulo": "The cyber risk management program aligns with the organization's mission and objectives",
    "aclaracion": """The cyber risk management program may be a component of an Enterprise Risk Management (ERM) program or may be a standalone program. If part of an ERM, the cyber risk program should be modeled after the enterprise-wide program to ensure that stakeholders are efficiently engaged and cyber risk information can be more easily integrated into overall ERM activities.

A standalone program should use the cyber risk management strategy, along with the organization's mission and objectives to build the direction of program activities through documents like policies and procedures. Relevant stakeholders should be engaged to ensure the activities of the program are in alignment with operational and business areas of the organization.

Regardless of whether the program is standalone or part of an ERM, the cyber risk program should take the risk appetite of the organization into account when forming program-level activities. The risk appetite of the organization is the amount of risk that the organization is willing to accept, as defined by senior leadership. Certain thresholds or boundaries may be established that would indicate if a risk is greater than organizational acceptance levels."""
},
        'RISK-1h':{
    "titulo": "The cyber risk management program is coordinated with the organization’s enterprise-wide risk management program",
    "aclaracion": """Alignment of these strategies avoids mismatched expectations between business and technical stakeholders. For example, the enterprise goals of protecting intellectual property and sensitive business data are supported by the cybersecurity goals of minimizing attack surfaces and establishing secure defaults. Cyber risks should be communicated as components or contributors to overall risk and should be communicated in the same terms where possible.

Within an enterprise that has no enterprise risk management functions, this practice may be implemented by aligning risk management practices to enterprise level management functions and ensuring that domain activities are occurring at the enterprise level as appropriate (for example, establishment of strategy, risk management program governance, stakeholder and leadership communication, resourcing, assignment of roles and responsibilities, tracking effectiveness)."""
},
        'RISK-2a':{
    "titulo": "Cyber risks are identified, at least in an ad hoc manner",
    "aclaracion": """Identification of cyber risks is a foundational risk management activity. It requires the organization to identify the types of threats, vulnerabilities, and disruptive events that can pose risk to the operational capacity of assets and services. Identified risks form a baseline from which a continuous risk management process can be established and managed."""
},
        'RISK-2b':{
    "titulo": "A defined method is used to identify cyber risks",
    "aclaracion": """A defined method is planned in advance, clearly described, made definite, and standardized. Employing a defined method to identify risks will aid the cyber risk management program in producing consistent outputs and better enable effective management of cyber risk. The organization may choose to define their own method or leverage standardized guidance, such as the NIST SP 800-30, *Guide for Conducting Risk Assessments*."""
},
        'RISK-2c':{
    "titulo": "Stakeholders from appropriate operations and business areas participate in the identification of cyber risks",
    "aclaracion": """The involvement of stakeholders from various parts of the organization is beneficial, because different perspectives from throughout the organization will lead to more comprehensive identification of risks. Stakeholders from operational areas may have a better understanding of how a risk could impact an operational process, while stakeholders in a business area may have more visibility into the impact of a risk across services."""
},
        'RISK-2d':{
    "titulo": "Identified cyber risks are consolidated into categories (for example, data breaches, insider mistakes, ransomware, OT control takeover) to facilitate management at the category level",
    "aclaracion": """Categories of cyber risk are established and may be based on common operational risks such as data breaches, insider mistakes, ransomware, or OT control takeover. The organization should determine the necessary granularity to effectively manage cyber risks. After a cyber risk is identified, it should be assigned to one of the defined categories. The categories will help the organization to more effectively analyze and respond to risks. The cyber risk categories may be a part of a larger taxonomy maintained by the organization’s risk management program that also includes key terms and definitions. This capability will help enable organizations to manage risks at the category level but managing risks at the category level is not required for implementation of this practice."""
},
        'RISK-2e':{
    "titulo": "Cyber risk categories and cyber risks are documented in a risk register or other artifact",
    "aclaracion": """The risk register is an inventory of all identified risks and their attributes, such as their risk statements, priorities, risk category (as defined in RISK-2d), and impact evaluation data. The risk register ensures that all identified risks are managed and that all staff involved in risk management activities are using the same risk information. The risk register may be used to manage risks individually or at the category level as defined in RISK-2d. For example, if an analyst identifies new indicators that change a previously identified risk, they can be added to the register and so that the information is available to all risk management stakeholders."""
},
        'RISK-2f':{
    "titulo": "Cyber risk categories and cyber risks are assigned to risk owners",
    "aclaracion": """The risk owner should be the person who has the authority and authorization within the organization to make decisions about how to respond to specific risk categories and risks and to assign budget for risk responses. Remember that a legitimate (but potentially harmful) response to a risk is to accept the risk. The risk owner must have the authority to accept a risk.

For a risk owner to fully accept a risk, it is important that they understand the risk and the potential impacts that may occur if the risk is realized. To determine if a risk owner has adequate authority for accepting a risk, it may help to consider whether the potential impacts of the risk may extend beyond the scope of her or his authority. It may also help to consider whether the potential risk owner has adequate authority and resources within her or his purview to make appropriate changes if the risk is deemed outside of the organization’s risk tolerance.

Assignment of a risk to a risk owner may involve some form of written attestation of their ownership of the risk. Assignment of ownership at the right level of authority helps ensure that risk responses are effectively executed."""
},
        'RISK-2g':{
    "titulo": "Cyber risk identification activities are performed periodically and according to defined triggers, such as system changes and external events",
    "aclaracion": """Cyber risks that can affect IT, OT, and information assets must be identified and addressed in order to actively manage the resilience of those assets and, more important, the services to which the assets are connected. The organization may use a structured risk assessment method to identify these risks according to triggers such as system changes and external events as established in the risk management strategy.

Risk assessments provide the necessary information to determine if identified risks are within the risk tolerances of the organization. Assessments also take existing mitigations and protections into account as part of the process. Risks identified via assessments should be added to the risk register, as recommended in RISK-2e."""
},
        'RISK-2h':{
    "titulo": "Cyber risk identification activities leverage asset inventory and prioritization information from the ASSET domain, such as IT and OT asset end of support, single points of failure, information asset risk of disclosure, tampering, or destruction",
    "aclaracion": """The disruption of asset productivity due to operational risk affects the ability of associated functions to meet their mission. Thus, the scope of risk assessments should focus on assets and activities whose disruption has the most potential impact on mission assurance. The asset inventory should include criteria that identifies assets that are most critical to the function."""
},
        'RISK-2i':{
    "titulo": "Vulnerability management information from THREAT domain activities is used to update cyber risks and identify new risks (such as risks arising from vulnerabilities that pose an ongoing risk to the organization or newly identified vulnerabilities)",
    "aclaracion": """Vulnerability information sources identified in the THREAT domain should be used in conjunction with the risk management process to identify new risks and update existing risks. For example, a new risk should be identified if a vendor publicly discloses a vulnerability that affects an IT asset."""
},
        'RISK-2j':{
    "titulo": "Threat management information from THREAT domain activities is used to update cyber risks and identify new risks",
    "aclaracion": """Threat information sources identified in the THREAT domain should be used in conjunction with the risk management process to identify new risks and update existing risks. For example, a new risk should be identified if threat intelligence indicates that a threat actor may be targeting the organization."""
},
        'RISK-2k':{
    "titulo": "Information from THIRD-PARTIES domain activities is used to update cyber risks and identify new risks",
    "aclaracion": """Information from THIRD-PARTIES activities should be used to identify new risks and update existing risks. For example, if open source information indicates that an equipment supplier has been breached, the organization should consider the impact and log a risk in the risk register."""
},
        'RISK-2l':{
    "titulo": "Information from ARCHITECTURE domain activities (such as unmitigated architectural conformance gaps) is used to update cyber risks and identify new risks",
    "aclaracion": """Periodic or continual evaluation should be leveraged to determine conformance gaps between the organization’s systems and networks and the cybersecurity architecture. Gaps in conformance should be logged as risks and remediation plans formed to close the gaps. The remediation plans should include information such as necessary resources to complete remediation and dates by which remediation will be completed."""
},
        'RISK-2m':{
    "titulo": "Cyber risk identification considers risks that may arise from or impact critical infrastructure or other interdependent organizations",
    "aclaracion": """Dependencies that exist between other critical infrastructure and interdependent organizations should be understood. If a utility service or other dependent service is not available for a significant duration, the organization should have an understanding of how this would impact operations. For example, if a natural disaster is impacting an internet service provider’s ability to provide internet services, risks that would stem from degraded communications between geographically dispersed organizational units and how it impacts the function should be considered and logged in the risk register."""
},
        'RISK-3a':{
    "titulo": "Cyber risks are prioritized based on estimated impact, at least in an ad hoc manner",
    "aclaracion": """Potential impact to the organization of identified risks should be evaluated and used to prioritize cyber risks. A higher priority cyber risk should receive greater attention when determining potential mitigations or responses. Prioritization should focus on criteria deemed important to the enterprise such as safety impacts, operational impacts, and financial impacts (e.g., cost of recovery, potential cost of downtime or lost data). Prioritization may use qualitative methods to indicate relative impact level (e.g., High, Medium, Low)."""
},
        'RISK-3b':{
    "titulo": "Defined criteria are used to prioritize cyber risks (for example, impact to the organization, impact to the community, likelihood, susceptibility, risk tolerance)",
    "aclaracion": """Potential consequences and other aspects of identified risks should be evaluated and prioritized using the risk criteria in a consistent manner. Risks may be categorized by source, type of threat, or another commonality. This analysis helps determine which risks merit the most attention given the organization’s unique operating circumstances, as well as how quickly they should be addressed.

A relative priority should be assigned to each risk (perhaps by category) using a consistent prioritization scheme. The intent of prioritization is to determine the cyber risks that most need attention because of their potential to affect operations. Typical components of an approach for risk prioritization include flow diagrams depicting the prioritization process, inputs to and outputs of the process, a list of relevant stakeholders involved in risk prioritization, and a scheme for ranking risks (high, medium, low, etc.).

Categorization and prioritization of risks help to right-size the number of risks being managed, as well as the amount of time and effort that an organization devotes to the management of identified cyber risks."""
},
        'RISK-3c':{
    "titulo": "A defined method is used to estimate impact for higher priority cyber risks (for example, comparison to actual events, risk quantification)",
    "aclaracion": """A defined method to estimate the impact of risks and risk categories (e.g., safety impacts, operational disruption, potential cost of downtime, cost of lost data, and cost of recovery) is beneficial since it provides a common comparison point for risks. This method helps identify and prioritize the most critical risks that could impact operations. Mathematical or statistical methods may be used to determine a value such as the potential cost if a risk is realized."""
},
        'RISK-3d':{
    "titulo": "Defined methods are used to analyze higher priority cyber risks (for example, analyzing the prevalence of types of attacks to estimate likelihood, using the results of controls assessments to estimate susceptibility)",
    "aclaracion": """A defined method to analyze risks and risk categories after prioritization ensures that analysis activities are repeatable and produce consistent results. Outputs from organizational processes or continual testing such as controls assessments may help the organization determine the susceptibility to a newly identified vulnerability."""
},
        'RISK-3e':{
    "titulo": "Organizational stakeholders from appropriate operations and business functions participate in the analysis of higher priority cyber risks",
    "aclaracion": """Organizational stakeholders from appropriate areas of the organization are necessary for comprehensive analysis of prioritized cyber risk categories and cyber risks. Specific stakeholders may be more appropriate for analyzing certain cyber risks or cyber risk categories and provide insight that cannot be gained from others in the organization. Additionally, stakeholders from various parts of the organization will provide different perspectives that will help gain a full understanding of risks and potential mitigations."""
},
        'RISK-3f':{
    "titulo": "Cyber risks are removed from the risk register or other artifact used to document and manage identified risks when they no longer require tracking or response",
    "aclaracion": """Once analysis by risk management stakeholders indicates that the realization of a cyber risk is no longer likely or the impact is not material, the risk should be removed from the risk register or other artifact that is used to document and manage identified risks. A defined process for removing risks should be followed that includes archiving analysis information and any lessons learned information that could be leveraged in the management of similar cyber risks in the future.

Cyber risk categories that no longer serve a purpose in the risk management process should also be removed. As the organization remediates the causes of risks, some cyber risk categories may become unnecessary or redundant.

Removing cyber risk categories and cyber risks once eliminated or impact is not material will help the organization more efficiently manage remaining risks. For example, the organization may remove a cyber risk related to an operating system if that operating system is no longer in use within the organization."""
},
        'RISK-3g':{
    "titulo": "Cyber risk analyses are updated periodically and according to defined triggers, such as system changes, external events, and information from other model domains",
    "aclaracion": """Cyber risks that can affect IT, OT, and information assets should be analyzed periodically or according to defined triggers to determine if criteria such as impact or probability have changed. An increased probability of a risk being realized may drive a change to the priority of the cyber risk and a different strategy to mitigate the cyber risk.

For each cyber risk, the organization should assign a date by which the risk must be reevaluated or a defined trigger that would drive reevaluation. Triggers may include a date on which an asset is no longer supported by a vendor or an internal metric that has exceeded a tolerance level."""
},
        'RISK-4a':{
    "titulo": "Risk responses (such as mitigate, accept, avoid, or transfer) are implemented to address cyber risks, at least in an ad hoc manner",
    "aclaracion": """Once risks to the function are identified, the organization should decide how to respond to those risks. Response begins with assigning a risk disposition to each risk or risk category, that is, a statement of the organization’s intention for addressing the risk.

Risk responses should be developed as part of the risk management strategy. Risk responses can vary widely across organizations but typically include:
● risk avoidance—altering operations to avoid the risk while still providing the essential service
● risk acceptance—acknowledgment of the risk but consciously not taking any action (in essence, accepting the potential consequences of the risk)
● risk transfer—assigning the risk to a willing and able entity
● risk mitigation—taking active steps to minimize the risk
● risk monitoring—performing further research and deferring action on the risk until the need to address the risk is apparent

Organizational risk response selection processes should clarify that it is not necessary to mitigate every identified risk. Risk avoidance, acceptance, or transfer should be considered in addition to mitigation."""
},
        'RISK-4b':{
    "titulo": "A defined method is used to select and implement risk responses based on analysis and prioritization",
    "aclaracion": """The organization should develop a defined list of acceptable risk responses and the definition of each response. It may be necessary to define approvals that are necessary for certain risk response strategies, such as accepting a risk.

Processes for other risk response strategies such as transference should also be considered to ensure that cyber risks have an individual responsible for tracking them to closure."""
},
        'RISK-4c':{
    "titulo": "Cybersecurity controls are evaluated to determine whether they are designed appropriately and are operating as intended to mitigate identified cyber risks",
    "aclaracion": """Cybersecurity control effectiveness should be evaluated by comparing the intended outcome of cybersecurity controls to the actual outcome. The organization may use performance metrics or other defined indicators to identify cybersecurity controls that are not designed appropriately.

For example, if a biometric authentication device has a high false negative rate and exceptions are made for personnel access, the configuration of the control should be evaluated to determine if tuning is necessary to improve performance of the device."""
},
        'RISK-4d':{
    "titulo": "Results from cyber risk impact analyses and cybersecurity control evaluations are reviewed together by enterprise leadership to determine whether cyber risks are sufficiently mitigated and risk tolerances are not exceeded",
    "aclaracion": """Unique insight can be gained from the fusion of results from cyber risk impact analyses and cybersecurity control evaluations.

For example, enterprise leadership may determine that moving some systems to the cloud increases availability and improves operations of an organization, but a cybersecurity control evaluation finds that misconfigurations of the environment could lead to compromise of confidentiality."""
},
        'RISK-4e':{
    "titulo": "Risk responses (such as mitigate, accept, avoid, or transfer) are reviewed periodically by leadership to determine whether they are still appropriate",
    "aclaracion": """Risk responses and defined methods to implement risk responses should be reviewed periodically to determine if they are still appropriate and effective at managing cyber risk for the organization. Changes in the operational environment such as new technology, new services, or new strategic partnerships may cause the organization to modify existing response strategies, create new response strategies, or retire response strategies."""
},
        'RISK-5a':{
    "titulo": "Documented procedures are established, followed, and maintained for activities in the RISK domain",
    "aclaracion": """The activities in the RISK domain, such as risk identification, risk impact estimation, and risk response implementation are formally documented in some way (such as standard operating procedures, process flow diagrams, RACI charts, and swim lane diagrams). The activities are intentionally designed or described to serve the organization rather than being ad hoc. Documenting procedures helps ensure that they are repeatable and produce expected outcomes. The level of detail included in documentation should be a sufficient to enable consistent performance of domain activities by different people and new employees assuming relevant domain experience and sufficient on-board training.

Also, procedure documentation is made available to and is used by relevant personnel. The documentation is updated as needed to reflect changes in the organizational or operational environment. Additionally, organizations may consider including exceptions processes in documented procedures to ensure that the organization reacts appropriately to unexpected events or situations."""
},
        'RISK-5b':{
    "titulo": "Adequate resources (people, funding, and tools) are provided to support activities in the RISK domain",
    "aclaracion": """When determining the adequacy of resources, it may help to consider whether there are any RISK domain activities not currently being performed that the organization would perform if it had additional people, funding, or tools. An additional consideration may be whether the organization has implemented all practices it has targeted for implementation and whether additional resources are necessary to address potential gaps.

Adequate resources are provided in the form of people, funding, and tools to ensure that RISK domain practices can be performed as intended. The performance of this practice can be evaluated by determining whether any desired practices have not been implemented due to a shortage of resources.

These are examples of people involved in RISK domain activities:
● staff responsible for defining risk criteria
● staff responsible for identifying risks
● staff responsible for developing and maintaining a risk taxonomy

These are examples of tools that might be used in RISK domain activities:
● methods for tracking open risks to closure
● techniques for identifying risks, such as interview techniques, questionnaires, and surveys
● quantitative methods for evaluating risk impacts

Adequacy of resources should be determined on an ongoing basis through regular reviews of the domain program and reviews of domain resources in budgeting activities. It is a common point of concern that there is not enough time to complete cybersecurity program activities. This is addressed primarily through increasing staff and secondarily through increasing funding and tools.

When determining the adequacy of staff, also consider whether the cybersecurity program has sufficient capacity so that the individuals that make up the program can regularly attend training, implement and maintain tools, and respond to incidents while conducting day-to-day operations and meeting the cybersecurity objectives of the organization."""
},
        'RISK-5c':{
    "titulo": "Up-to-date policies or other organizational directives define requirements for activities in the RISK domain",
    "aclaracion": """Activities in the RISK domain receive documented guidance and direction from the organization in the form of policies or similar directives. Strategic business objectives drive the development of documented policies or other organizational directives to ensure activities support the accomplishment of the organization’s mission.

Policies or other organizational directives for risk management may contain
● responsibility, authority, and ownership for performing RISK domain activities
● procedures, standards, and guidelines for risk management activities, such as identifying sources and categories of risk and determining risk responses
● risk criteria
● list of triggers that initiate risk identification activities
● methods for measuring adherence to policy, exceptions granted, and policy violations
● procedures for the granting and management of exceptions"""
},
        'RISK-5d':{
    "titulo": "Responsibility, accountability, and authority for the performance of activities in the RISK domain are assigned to personnel",
    "aclaracion": """The intent of this practice is that specific people (or people in specific roles) are held accountable for ensuring the achievement of expected results of RISK domain activities and that they are given the appropriate authority to act and to perform their assigned responsibilities.

These are examples of how to formalize responsibility and authority for RISK domain activities:
● defining roles and responsibilities in policies (see RISK-3c)
● developing position descriptions and conducting associated performance management activities
● including process tasks and responsibility for these tasks in position descriptions
● developing and implementing contractual instruments (including service level agreements) with external entities to establish responsibility and authority for performing RISK domain tasks on outsourced functions
● including RISK domain tasks in measuring performance of external entities against contractual instruments

Additionally, consider how the knowledge developed by personnel within this domain should be managed and shared. This includes determining what processes and tools should be used for knowledge sharing and identifying who will be responsible for making the best use of internal knowledge."""
},
        'RISK-5e':{
    "titulo": "Personnel performing activities in the RISK domain have the skills and knowledge needed to perform their assigned responsibilities",
    "aclaracion": """The organization must identify the skills and knowledge needed to perform RISK domain activities and identify skill and knowledge gaps in existing personnel. The organization can address gaps either by hiring qualified personnel or training existing personnel. It is important to note that managing and securing many technologies (such as virtualized or cloud-based environments) require specific training in specialized equipment and practices. Care should be taken to ensure that the level of skills and knowledge of personnel managing and securing specialized technologies is commensurate with the importance of and risk posed by those technologies.

Additionally, skill and knowledge assessments should be repeated as operational environments change over time.

For example, in the RISK domain, skills and knowledge are needed for
● tools, techniques, and methods used to identify, analyze, mitigate, and monitor operational risks
● developing, implementing, and monitoring risk responses
● managing a risk register
● defining organizational risk criteria"""
},
        'RISK-5f':{
    "titulo": "The effectiveness of activities in the RISK domain is evaluated and tracked",
    "aclaracion": """The organization should measure the performance of RISK activities to ensure they are being performed as described in plans, policies, and procedures for the RISK domain. Appropriate metrics should be developed and collected to detect deviations in performance and measure the extent to which RISK domain activities are achieving their intended purpose."""
},})

raw_descripcion_c2m2.update({
        'ACCESS-1a':{
    "titulo": "Identities are provisioned, at least in an ad hoc manner, for personnel and other entities such as services and devices that require access to assets",
    "aclaracion": """Provisioning refers to the creation or registration of identities. This involves identifying the entity and documenting attributes such as role and position in the organization.

Provisioning is performed for persons, devices, systems, and processes, whether internal or external to the organization. Thus, a vendor, agency, or business partner may be registered as an identity by the organization, as could a system or process from an external organization. In some cases, organizations may need to use shared identities, such as group accounts.

A best practice for provisioning is the identity profile. The profile contains all of the relevant information necessary to describe the unique attributes, roles, and responsibilities of the associated entity. The identity profile is generally initiated and approved by the organizational unit or line of business to which the entity belongs and where decisions about use of organizational assets can be made."""
},
        'ACCESS-1b':{
    "titulo": "Credentials (such as passwords, smartcards, certificates, and keys) are issued for personnel and other entities that require access to assets, at least in an ad hoc manner",
    "aclaracion": """Prior to giving personnel and other entities access to organizational assets, the organization should issue credentials to prove that the individual requesting access has the necessary privileges to access the assets. Entities may include individuals (internal or external to the organization) as well as devices, systems, or processes that require access to assets. The privileges associated with those credentials should be in line with the operational requirements."""
},
        'ACCESS-1c':{
    "titulo": "Identities are deprovisioned, at least in an ad hoc manner, when no longer required",
    "aclaracion": """When a person, object, or entity ceases to exist in the organization, the associated identity and all of its access privileges and restrictions should be eliminated. The failure to deprovision an identity can result in significant operational risk to an organization because it may provide an identity to which an unauthorized (and perhaps unknown) person, object, or entity can associate. If this occurs and its access privileges have not been terminated, the identity can be stolen along with all of the existing privileges."""
},
        'ACCESS-1d':{
    "titulo": "Password strength and reuse restrictions are defined and enforced",
    "aclaracion": """Password strength and reuse requirements may not be supported by all assets within the function. Where feasible, these requirements may be informed by safety and operational considerations, the organization's risk tolerance, the organization's threat profile (THREAT-2e), asset priority, the sensitivity of information, or other considerations."""
},
        'ACCESS-1e':{
    "titulo": "Identity repositories are reviewed and updated periodically and according to defined triggers, such as system changes and changes to organizational structure",
    "aclaracion": """Periodic review of identities can help the organization ensure they remain viable and accurate. The periodic review should be performed by the organization with the intent of identifying identities that are no longer valid, are duplicated, or that have changed materially but were not detected by the change management process. Reviews may also uncover identities with invalid roles or responsibilities to which access privileges have been provisioned.

Invalid or duplicated identities can result in unauthorized use and modification of information, use of systems and technology, or entry to and use of facilities."""
},
        'ACCESS-1f':{
    "titulo": "Identities are deprovisioned within organization-defined time thresholds when no longer required",
    "aclaracion": """Deprovisioning should occur as a result of the staff change or termination process. The organization should define a time-based requirement within which the deprovisioning should be done. For example, upon a termination, deprovisioning should occur immediately; for staff transitions to new positions, the time frame might be longer.

For timely deprovisioning to be possible, there must be a process for human resources departments to feed termination information to those who are responsible for maintaining the organization’s identity repositories. Deprovisioning may also be the result of corrective actions taken after a review to remedy situations where the time thresholds were not met."""
},
        'ACCESS-1g':{
    "titulo": "The use of privileged credentials is limited to processes for which they are required",
    "aclaracion": """Privileged accounts represent higher risk to IT and OT assets. An organization may control the use of privileged credentials through administrative means, such as a policy that restricts the use of a local administrative accounts to required tasks and prohibits use of privileged accounts for day-to-day work functions. Alternatively, an organization may implement technical controls to restrict privileged accounts from accessing resources that do not require elevated privileges."""
},
        'ACCESS-1h':{
    "titulo": "Stronger credentials, multifactor authentication, or single use credentials are required for higher risk access (such as privileged accounts, service accounts, shared accounts, and remote access)",
    "aclaracion": """The requirements for credentials used to access the organization’s assets should be commensurate with the risk associated with the assets. If an organization uses a matrix for determining the potential impact and priority of risks, it may develop a companion matrix that specifies credential and authentication requirements for each level of impact. For example, for remote access to a system with risks that could result in significant impact (level 4 of 5) and a high likelihood of occurrence (level 4 of 5), a commensurate requirement might establish that personnel must use strong credentials, multifactor authentication, or single use credentials. In situations where strong credentials (such as MFA) may be warranted, but are precluded by technological limitations, consider implementing the strongest available authentication configurations and implementing compensating controls if deemed appropriate based on risk and operational considerations.

Multifactor authentication (MFA) involves the use of two or more factors to achieve verification of an identity. Factors include (1) something you know, such as a password, (2) something you have, such as a token, (3) something you are, such as a fingerprint, or (4) something that indicates you are where you say you are, such as a GPS token. For the example above, personnel could be required to authenticate using a login ID, a password, and a token.

Single use credentials may be implemented through a privileged access management (PAM) solution. Functionality provided by a PAM include role-based access to privileged credentials, automated rotation of passwords, integration with MFA, and auditing of privileged credential use.

These are specific examples of access that may pose higher risk to the function:
● privileged accounts
● service accounts
● shared accounts (Use of these should be discouraged in general, but not possible in certain legacy IT and OT assets, where additional controls are appropriate such as stronger credentials as mentioned in this practice, strong physical access controls, or others.)
● remote access
● administrative accounts
● emergency access
● access to sensitive assets
● access to cloud or virtual asset management systems
● cryptographic key management accounts
● backup accounts

(Note that as requirements for stronger or multifactor credentials are established for more of these types of access, the higher the organization moves on the spectrum of maturity.)

Additionally, it is important to note that the word risk is being used in this practice in the general sense of the word and not intended to refer to any specific risks identified in the Risk Management domain of the C2M2. However, organizations should consider access to IT and OT assets and the controls applied to that access during the risk identification, analysis and response activities discussed in the Risk Management domain."""
},
        'ACCESS-1i':{
    "titulo": "Multifactor authentication is required for all access, where feasible",
    "aclaracion": """Multifactor authentication may not be supported by all assets within the function. Where feasible, stronger authentication controls, such as multifactor authentication reduce the risk of account misuse resulting from compromised credentials. Where multifactor authentication is not feasible, organizations may consider implementing mitigating controls depending on their risk appetite, threat environment, and operational needs."""
},
        'ACCESS-1j':{
    "titulo": "Identities are disabled after a defined period of inactivity, where feasible",
    "aclaracion": """Enforcement of identity deprovisioning based on periods of inactivity can reduce the risk of a dormant account being misused or subject to malicious activity. The period of inactivity must be established by the organization commensurate with potential risk. For example, temporary identities supplied to contractors might be appropriately disabled after a period of 30 days or less. An organization may implement this control by first monitoring last logon timestamp or other attributes to identify potential periods of inactivity. Using this information, identities that have been inactive for a defined period of time can be identified and disabled or removed if no longer needed. The efficiency of this activity may be improved by developing a list of accounts that by nature have long periods of dormancy but are also still necessary to meet operational requirements. While this practice may be enforced by automated means, it is important to carefully consider the impacts to operations prior to implementing automated deprovisioning."""
},
        'ACCESS-2a':{
    "titulo": "Logical access controls are implemented, at least in an ad hoc manner",
    "aclaracion": """Access controls are a key element of the protection provided to assets. Access privileges and restrictions describe the level and extent of access provided to identities. Access privileges should be commensurate with the various roles represented by an identity."""
},
        'ACCESS-2b':{
    "titulo": "Logical access privileges are revoked when no longer needed, at least in an ad hoc manner",
    "aclaracion": """Asset owners and custodians are responsible for revoking logical access privileges when no longer required, such as upon an employee’s termination or transition to a new role. Generally, staff should maintain the minimum set of privileges needed to perform their assigned responsibilities. Revoking logical access that is no longer required helps prevent aggregation of access privileges."""
},
        'ACCESS-2c':{
    "titulo": "Logical access requirements are established and maintained (for example, rules for which types of entities are allowed to access an asset, limits of allowed access, constraints on remote access, authentication parameters)",
    "aclaracion": """It is the asset owner’s responsibility to ensure that requirements for protecting and sustaining assets are defined for assets under the owner’s control, including requirements for controlling logical access (for example, rules for which types of entities are allowed to access an asset, the limits of allowed access, constraints on remote access, and authentication parameters). For example, the logical access requirements for a specific asset might allow remote access by a vendor only during specified and preplanned maintenance intervals and might also require multifactor authentication for such access. As another example, it may be appropriate to apply additional logical access controls (such as peer review) to high-priority assets.

There are several models for access control, such as discretionary access control (DAC), mandatory access control (MAC), role-based access control (RBAC), policy-based access control (PBAC), and attribute-based access control (ABAC). Selection of an access control model will vary based on several factors, such as the operating environment and feasibility of implementation. For example, an organization may choose to implement an access control model that is supported by current infrastructure, such as RBAC, and plan for future implementation of a more advanced model, such as ABAC, as part of an acquisition of new infrastructure the supports additional access control capabilities.

Advanced security models, such as Zero Trust, may also inform the development of access requirements. For example, implementation of Zero Trust principles may include the ability to collect and use additional information (such as behavioral information, geolocation information, threat intelligence, and other contextual information) as part of access policy enforcement."""
},
        'ACCESS-2d':{
    "titulo": "Logical access requirements incorporate the principles of least privilege",
    "aclaracion": """The principle of least privilege is a security requirement that establishes limitations on authorized users only to the privileges they require to perform assigned tasks in accordance with their job responsibilities and roles and nothing more. Organizations employ the principle of least privilege when considering the assignment of access rights and controls for specific duties and systems (including specific functions, ports, protocols, and services). The principle of least privilege also applies to information system processes, ensuring that the processes operate at privilege levels no higher than necessary to accomplish required organizational missions and/or functions. Organizations consider the principle of least privilege in the creation of additional processes, roles, and information system accounts as necessary. Organizations also apply the principle of least privilege to the design, development, implementation, and operations of IT and OT systems. Enforcing the principle of least privilege is an important consideration for implementation of Zero Trust principles."""
},
        'ACCESS-2e':{
    "titulo": "Logical access requirements incorporate the principle of separation of duties",
    "aclaracion": """This principle should be included in access requirements to avoid or reduce the potential impact of errors or malicious activities and to prevent potential fraud. For example, the individual requesting access should not also be the person granting access, and the person requesting access should be granted only the minimum set of privileges needed to perform assigned responsibilities. As noted elsewhere in the model, it is important to consider access privileges for devices, systems, and processes that require access to assets and how separation should be applied. For example, systems performing critical safety functions may require additional scrutiny regarding which people or entities may access them, including process control systems they protect."""
},
        'ACCESS-2f':{
    "titulo": "Logical access requests are reviewed and approved by the asset owner",
    "aclaracion": """Privileges for logical access to an asset are assigned and approved by asset owners, custodians, or authorized delegates based on the role of the person, object, or entity that is requesting access. The asset owner or custodian is responsible for granting logical access privileges based on the identity’s role and the asset’s cybersecurity requirements. Asset owners and custodians must be aware of which particular identities require access to their assets and must validate the requirement with respect to business and cybersecurity requirements before granting approval."""
},
        'ACCESS-2g':{
    "titulo": "Logical access privileges that pose higher risk to the function receive additional scrutiny and monitoring",
    "aclaracion": """Privileged access, service accounts, shared accounts, and remote access should be subject to stricter control than routine user access. Additional scrutiny might require that access requests are approved by more than one person or an individual with a higher level of authority than standard user access requests. Additional monitoring might entail logging the use of elevated privileges. As an example, in a mature organization, privileged access to shared accounts may be implemented through provisioned credentials that are valid only for the time needed to perform an approved change. Additionally, staff may be monitored through closed-circuit television and screen captures while those credentials are in use.

These are specific examples of access that may pose higher risk to the function:
● privileged accounts
● service accounts
● shared accounts
● remote access
● administrative accounts
● emergency access
● access to sensitive assets
● access to cloud or virtual asset management systems
● cryptographic key management accounts
● backup accounts

Additionally, it is important to note that the word risk is being used in this practice in the general sense of the word and not intended to refer to any specific risks identified in the Risk Management domain of the C2M2. However, organizations should consider access to IT and OT assets and the sufficiency of controls to manage access as potential sources of risk that should be considered in the risk identification, analysis and response activities discussed in the Risk Management domain."""
},
        'ACCESS-2h':{
    "titulo": "Logical access privileges are reviewed and updated to ensure conformance with access requirements periodically and according to defined triggers, such as changes to organizational structure, and after any temporary elevation of privileges",
    "aclaracion": """Constant change in the operational environment creates the potential that at any time the current level of logical access provided to persons, objects, and entities (as reflected in access privileges) may not match the level of need based on current logical access requirements. The organization should define a schedule for regular review of logical access privileges to ensure that the requirements they have set for their assets are being implemented through proper assignment of logical access privileges and implementation of corresponding logical access controls.

Certain temporary events such as projects or incident responses may require granting situation-based privileged logical access. A logical access review should be a necessary step in the closeout process of those events."""
},
        'ACCESS-2i':{
    "titulo": "Anomalous logical access attempts are monitored as indicators of cybersecurity events",
    "aclaracion": """Monitoring is done on logical access attempts, and any anomalies detected (such as an attempted login with a user name that doesn’t exist within the system) are tagged as requiring further review to determine whether they are indicators of cybersecurity events (rather than user error, for example)."""
},
        'ACCESS-3a':{
    "titulo": "Physical access controls (such as fences, locks, and signage) are implemented, at least in an ad hoc manner",
    "aclaracion": """For the purpose of the model, these controls are intended for the protection of IT, OT, and information assets (for example, locks that control entry to a data center). Additionally, it is important to consider that the effectiveness of some types of physical access controls, such as keys and badges, may be significantly impacted by the way in which they are managed and secured."""
},
        'ACCESS-3b':{
    "titulo": "Physical access privileges are revoked when no longer needed, at least in an ad hoc manner",
    "aclaracion": """Asset owners and custodians are responsible for revoking physical access privileges when they are no longer required by whoever (or whatever) they were assigned to, such as upon an employee's termination or transition to a new role. Generally, staff should maintain the minimum set of privileges needed to perform their assigned responsibilities. Revoking physical access that is no longer required helps prevent aggregation of access privileges."""
},
        'ACCESS-3c':{
    "titulo": "Physical access logs are maintained, at least in an ad hoc manner",
    "aclaracion": """It is the asset owner's responsibility to ensure that logging of physical access meets the requirements for protecting and sustaining the asset under the owner's control. Logging may be completed via manual means such as a paper log or through automated means such as data collected via physical access control systems."""
},
        'ACCESS-3d':{
    "titulo": "Physical access requirements are established and maintained (for example, rules for who is allowed to access an asset, how access is granted, limits of allowed access)",
    "aclaracion": """It is the asset owner’s responsibility to ensure that requirements for protecting and sustaining assets are defined for assets under the owner’s control, including requirements for controlling physical access. For example, physical access requirements for vendor visits to a data center might require issuance of a temporary badge, escorted access, and a staff member monitoring the visitor's activities."""
},
        'ACCESS-3e':{
    "titulo": "Physical access requirements incorporate the principle of least privilege",
    "aclaracion": """The principle of least privilege should be incorporated whenever possible when determining physical access requirements to avoid or reduce the potential impact of errors or malicious activities. For example, the person requesting access to a facility should only be granted access to the areas needed to perform assigned responsibilities."""
},
        'ACCESS-3f':{
    "titulo": "Physical access requirements incorporate the principle of separation of duties",
    "aclaracion": """The principle of separation of duties should be incorporated whenever possible when determining physical access requirements to avoid or reduce the potential impact of errors or malicious activity. For example, an employee may have physical access privileges to enter a facility but may not have access to a server closet."""
},
        'ACCESS-3g':{
    "titulo": "Physical access requests are reviewed and approved by the asset owner",
    "aclaracion": """A procedure exists by which asset owners, custodians, or authorized delegates review and approve requests for assets that they are responsible for. Asset owners and custodians should be aware of which identities require access to their assets and be able to validate the requirement with respect to business and cybersecurity requirements before granting approval."""
},
        'ACCESS-3h':{
    "titulo": "Physical access privileges that pose higher risk to the function receive additional scrutiny and monitoring",
    "aclaracion": """Facilities or areas of facilities where assets that pose a higher risk to the function reside may have additional or stricter physical access controls. Additional scrutiny might mean that access requests are approved by more than one person or an individual with a higher level of authority than standard access requests. Additional monitoring might entail additional access logging requirements, additional surveillance of the environment, additional badging and escorting requirements for visitors. This may be implemented via an additional access factor(s), additional logging, or active monitoring by security guards. As an example, an organization may have a general badging system for facility access but also require a PIN to be entered for physical access to a portion of the facility.

Additionally, it is important to note that the word risk is being used in this practice in the general sense of the word and not intended to refer to any specific risks identified in the Risk Management domain of the C2M2. However, organizations should consider access to IT and OT assets and the sufficiency of controls to manage access as potential sources of risk that should be considered in the risk identification, analysis and response activities discussed in the Risk Management domain."""
},
        'ACCESS-3i':{
    "titulo": "Physical access privileges are reviewed and updated",
    "aclaracion": """Constant change in the operational environment creates the potential that at any time the current level of physical access provided to persons (as reflected in access privileges) may not match the level of need based on current physical access requirements. The organization should define a schedule for regular review of physical access privileges to ensure that the requirements they have set for their assets are being implemented through proper assignment of physical access privileges and implementation of corresponding physical access controls.

Certain temporary events such as projects or incident responses may require granting situation-based privileged physical access. A physical access review should be a necessary step in the closeout process of those events."""
},
        'ACCESS-3j':{
    "titulo": "Physical access is monitored to identify potential cybersecurity events",
    "aclaracion": """Monitoring is done on physical access attempts, and any anomalies detected (such as unapproved access attempts) are tagged as requiring further review to determine whether they are indicators of cybersecurity events (rather than an error, for example)."""
},
        'ACCESS-4a':{
    "titulo": "Documented procedures are established, followed, and maintained for activities in the ACCESS domain",
    "aclaracion": """The activities in the ACCESS domain are formally documented in some way (such as standard operating procedures, process flow diagrams, RACI charts, and swim lane diagrams). The activities are intentionally designed or described to serve the organization rather than being ad hoc. Documenting procedures helps ensure that they are repeatable and produce expected outcomes. The level of detail included in documentation should be a sufficient to enable consistent performance of domain activities by different people and new employees (with relevant domain experience and sufficient on-boarding training).

Also, procedure documentation is made available to and is used by relevant personnel. The documentation is updated as needed to reflect changes in the organizational or operational environment. Additionally, organizations may consider including exceptions processes in documented procedures to ensure that the organization reacts appropriately to unexpected events or situations."""
},
        'ACCESS-4b':{
    "titulo": "Adequate resources (people, funding, and tools) are provided to support activities in the ACCESS domain",
    "aclaracion": """When determining the adequacy of resources, it may help to consider whether there are any ACCESS domain activities not currently being performed that the organization would perform if it had additional people, funding, or tools. An additional consideration may be whether the organization has implemented all practices it has targeted for implementation and whether additional resources are necessary to address potential gaps.

Adequate resources are provided in the form of people, funding, and tools to ensure that ACCESS domain practices can be performed as intended. The performance of this practice can be evaluated by determining whether any desired practices have not been implemented due to a shortage of resources.

These are examples of people involved in ACCESS domain activities:
● staff responsible for establishing identities and for authorizing and assigning roles to identities
● staff responsible for submitting access requests, and asset owners responsible for reviewing and approving access requests

These are examples of tools that might be used in ACCESS domain activities:
● access request and approval management systems and methods
● access privilege database systems
● tools, techniques, and methods for creating identity profiles, associating specific access privileges with roles, reviewing access privileges, and managing changes to identities

Adequacy of resources should be determined on an ongoing basis through regular reviews of the domain program and reviews of domain resources in budgeting activities. It is a common point of concern that there is not enough time to complete cybersecurity program activities. This is addressed primarily through increasing staff and secondarily through increasing funding and tools.

When determining the adequacy of staff, also consider whether the cybersecurity program has sufficient capacity so that the individuals that make up the program can regularly attend training, implement and maintain tools, and respond to incidents while conducting day-to-day operations and meeting the cybersecurity objectives of the organization."""
},
        'ACCESS-4c':{
    "titulo": "Up-to-date policies or other organizational directives define requirements for activities in the ACCESS domain",
    "aclaracion": """Activities in the ACCESS domain receive documented guidance and direction from the organization in the form of policies or similar directives. Strategic business objectives drive the development of documented policies or other organizational directives to ensure activities support the accomplishment of the organization’s mission.

Policies or other organizational directives for the ACCESS domain may contain
● responsibility, authority, and ownership for performing ACCESS domain activities, including requesting, approving, and providing access
● rules for access requests that originate from outside of the organization
● procedures, standards, and guidelines for approving and provisioning identity profiles, assigning roles to identities, assigning access privileges to roles, and other ACCESS domain activities
● requirements for the frequency of reviewing and updating identity repositories and reviewing credentials
● time thresholds for deprovisioning identities
● procedures for the granting and management of exceptions
● procedures for measuring adherence to policy, exceptions granted, and policy violations"""
},
        'ACCESS-4d':{
    "titulo": "Responsibility, accountability and authority for the performance of activities in the ACCESS domain are assigned to personnel",
    "aclaracion": """The intent of this practice is that specific people (or people in specific roles) are held accountable for ensuring the achievement of expected results of ACCESS domain activities and that they are given the appropriate authority to act and to perform their assigned responsibilities.

These are examples of how to formalize responsibility and authority for ACCESS domain activities:
● defining roles and responsibilities in policies (see ACCESS-3c)
● developing position descriptions and conducting associated performance management activities
● including process tasks and responsibility for these tasks in position descriptions
● developing and implementing contractual instruments (including service level agreements) with external entities to establish responsibility and authority for performing ACCESS domain tasks on outsourced functions
● including ACCESS domain tasks in measuring performance of external entities against contractual instruments

Additionally, consider how the knowledge developed by personnel within this domain should be managed and shared. This includes determining what processes and tools should be used for knowledge sharing and identifying who will be responsible for making the best use of internal knowledge."""
},
        'ACCESS-4e':{
    "titulo": "Personnel performing activities in the ACCESS domain have the skills and knowledge needed to perform their assigned responsibilities",
    "aclaracion": """The organization must identify the skills and knowledge needed to perform ACCESS domain activities and identify skill and knowledge gaps in existing personnel. The organization can address gaps either by hiring qualified personnel or training existing personnel. It is important to note that managing and securing many technologies (such as virtualized or cloud-based environments) require specific training in specialized equipment and practices. Care should be taken to ensure that the level of skills and knowledge of personnel managing and securing specialized technologies is commensurate with the importance of and risk posed by those technologies.

Additionally, skill and knowledge assessments should be repeated as operational environments change over time.

For example, in the ACCESS domain, skills and knowledge are needed for
● associating identities with roles and assign appropriate access privileges based on these
● managing identities in a manner appropriate for accessing each type of organizational asset
● tools, techniques, and methods used to manage and maintain identities
● tools, techniques, and methods used to manage access privileges"""
},
        'ACCESS-4f':{
    "titulo": "The effectiveness of activities in the ACCESS domain is evaluated and tracked",
    "aclaracion": """The organization should measure the performance of ACCESS activities to ensure they are being performed as described in plans, policies, and procedures for the ACCESS domain. Appropriate metrics should be developed and collected to detect deviations in performance and measure the extent to which ACCESS domain activities are achieving their intended purpose."""
},})

raw_descripcion_c2m2.update({
        'SITUATION-1a':{
    "titulo": "Logging is occurring for assets that are important to the delivery of the function, at least in an ad hoc manner",
    "aclaracion": """Enable logging for important assets. Some activities that may be logged include the actions of persons, objects, and entities when they access and use assets, events that can disrupt delivery of the function, changes to assets that deviate from baseline configurations, unexpected assets connecting to networks, and any unexpected or suspicious activity. This may also include unintentionally powered off, deleted, or "resource exhausted" virtualized assets."""
},
        'SITUATION-1b':{
    "titulo": "Logging is occurring for assets within the function that may be leveraged to achieve a threat objective, wherever feasible",
    "aclaracion": """This practice builds on the logging activities identified in SITUATION-1a to include assets that may be used in the pursuit of threat actor objectives. A threat actor may leverage multiple tactics, such as those defined in the MITRE ATT&CK Framework, to achieve their ultimate threat objective (for example, extortion, data manipulation, IP theft, customer data theft, sabotage). Logging may not be feasible for all types of assets within the function. Where logging is not feasible, organizations may consider implementing mitigating controls, such as limiting physical or logical access."""
},
        'SITUATION-1c':{
    "titulo": "Logging requirements are established and maintained for IT and OT assets that are important to the delivery of the function and assets within the function that may be leveraged to achieve a threat objective",
    "aclaracion": """Define logging requirements for all important IT and OT assets. For example, capturing failed login attempts can point to confidentiality issues, unauthorized changes can indicate integrity issues, and log entries on system down time can reveal availability issues. Requirements for logging may differ for different assets, such as operations technology, field devices, mobile devices, and assets that reside in the cloud. For virtual networks, additional tools or processes may be necessary to enable logging of virtual network traffic. Logs from the cloud, including both cloud infrastructure and cloud assets, should be defined by the organization in the logging requirements as applicable. In addition to the types of events to be logged, organizations should consider what logging requirements may be appropriate such as how logs are to be protected, chain of custody considerations, or retention timelines.

Example events that may be logged:

1. Operating system and application administration events
   ● account creation and deletion
   ● account privilege assignment
   ● configuration changes or software installation

2. Operating system and application usage events
   ● start up, shut down, and failure of services and applications
   ● network connections and failures
   ● successful and unsuccessful log on attempts
   ● application failures
   ● email and web traffic
   ● systems and files accessed by users

3. Events occurring on network devices such as
   ● firewalls
   ● switches
   ● routers
   ● wireless access points

4. Events occurring on OT devices such as
   ● human machine interfaces (HMIs) and operator workstations
   ● protection relays
   ● programmable logic controllers (PLCs) and remote terminal units (RTUs)
   ● smart meters"""
},
        'SITUATION-1d':{
    "titulo": "Logging requirements are established and maintained for network and host monitoring infrastructure (for example, web gateways, endpoint detection and response software, intrusion detection and prevention systems)",
    "aclaracion": """Define logging requirements for all network and host monitoring infrastructure. These requirements may be different from other IT and OT assets as they may provide additional information that could be useful when building a complete understanding of activity within the organization’s networks. For example, event logs from a web gateway that show connections to websites that were blocked because they violated the company’s policy."""
},
        'SITUATION-1e':{
    "titulo": "Log data are being aggregated within the function",
    "aclaracion": """Collect log data from different assets and aggregate it in a central repository. Aggregation may be performed within the function or elsewhere in the enterprise depending on several considerations such as enterprise architecture and regulatory requirements. The repository may be a simple log server, or log management infrastructure that includes centralized log servers and log data storage, or a vendor-supported security information and event management (SIEM) system. Doing so makes log data available even when individual assets are offline or destroyed. Aggregation can be especially beneficial for gathering information from operations technology assets with a limited ability to log locally. Additionally, by aggregating log data from various assets, the organization can correlate data to identify patterns and anomalies."""
},
        'SITUATION-1f':{
    "titulo": "More rigorous logging is performed for higher priority assets",
    "aclaracion": """Logging requirements defined in SITUATION-1c and SITUATION-1d are enhanced to include consideration of asset-level risks that have been identified through risk management activities, so that more rigorous logging is performed for higher risk assets. In the context of this practice, more rigorous describes a logging approach that is complete and comprehensive, includes coverage of all key controls, is regularly reviewed and adjusted based on environmental changes, and is persistent and continuous (rather that intermittent and discrete.).

For example, for the management of virtualized assets, the organization may require additional log information to be captured such as user ID, timestamps, and the IP address of the user’s terminal. Organizations that have very mature logging capabilities with no opportunity for further implementation of this practice as written should consider a response of fully implemented.

A list of example events that may be logged is provided in the help text for practice SITUATION-1c."""
},
        'SITUATION-2a':{
    "titulo": "Periodic reviews of log data or other cybersecurity monitoring activities are performed, at least in an ad hoc manner",
    "aclaracion": """Regular review and audit of event logs (manually or by automated tools) is a critical monitoring activity that is essential for situational awareness (e.g., through the detection of cybersecurity events or weaknesses). For example, logs may provide data about changes in the user environment that can result in necessary changes in access privileges or trigger alerts when systems important to the delivery of the function are unavailable. Another example of this is unintentionally powered off, deleted, or "resource exhausted" virtualized assets that may trigger alerts to ensure administrators are aware of system updates or patches that may not have been applied to these systems while they were offline or unable to respond."""
},
        'SITUATION-2b':{
    "titulo": "Data and alerts from network and host monitoring infrastructure assets are periodically reviewed, at least in an ad hoc manner",
    "aclaracion": """Anomalous activity is activity that is inconsistent with or deviating from what is usual, normal, or expected. Monitoring should provide the information that the organization needs to determine whether it is being subjected to a cybersecurity event that may require action to prevent organizational impact. This may include, for example, review of network log data to identify unauthorized connections to assets important to the delivery of the function. This may also include observations by control room personnel and other operations staff of unexpected system responses, sensor readings, or other unexplained activity exhibited by operational systems. Part of the intention of this practice is to include people as an element of an organization's overall approach to monitoring its systems."""
},
        'SITUATION-2c':{
    "titulo": "Monitoring and analysis requirements are established and maintained for the function and address timely review of event data",
    "aclaracion": """Monitoring and analysis requirements define the activities needed to provide information to stakeholders across the function on a regular basis to protect and sustain IT, OT, and information assets essential for the delivery of the function. The development of requirements should identify key stakeholders and how the monitoring and analysis requirements will satisfy their information needs. Monitoring requirements may be different for assets such as operations technology, field devices, mobile devices, virtualized assets, and assets residing in the cloud. The requirements should describe what data should be collected and how it should be analyzed. Requirements should also specify time parameters for review of collected data and how the data will be distributed.

Requirements should consider:
  • type of data and extent of data necessary
  • the granularity of data necessary
  • the format(s) of the data
  • the distribution frequency of the data
  • how the data will be distributed
  • the retention of the data
  • how often reviews should be performed"""
},
        'SITUATION-2d':{
    "titulo": "Indicators of anomalous activity are established and maintained based on system logs, data flows, network baselines, cybersecurity events, and architecture and are monitored across the IT and OT environments",
    "aclaracion": """The organization should define and monitor for indicators of anomalous activity that are relevant to its operations. Indicators are signs that an incident may have occurred or may be occurring now. These might include failed login attempts, new device connections, port scanning, large volume file transfers, and availability variances for a system. Indicators may not necessarily be malicious, but they deviate from the norm and warrant additional monitoring.

Indicators of anomalous activity may also be identified through analysis of "near miss" cybersecurity events. These may include events internal to your organization or those occurring externally at another organization. Indicators may not necessarily be malicious, but they deviate from the norm and warrant additional monitoring."""
},
        'SITUATION-2e':{
    "titulo": "Alarms and alerts are configured and maintained to support the identification of cybersecurity events",
    "aclaracion": """Monitoring requirements should include specifications for alarms and alerts to aid in the identification of cybersecurity events, such as thresholds, durations, and sources of activity. For example, an alarm might be configured to be triggered when connection requests exceed a specific number that is the established maximum for normal activity, thus indicating the possibility of a denial of service attack."""
},
        'SITUATION-2f':{
    "titulo": "Monitoring activities are aligned with the threat profile (THREAT-2e)",
    "aclaracion": """Monitoring requirements should include (among other things) activities that collect information relevant to the function’s threat profile. To align monitoring with the threat profile, organizations should review the targeted assets, objectives, and attack methods that may be employed by threat actors and adjust monitoring activities accordingly. For example, if the threat profile includes a threat involving a nation state actor known to use spear phishing, email could be monitored for specific characteristics known to occur in those phishing emails."""
},
        'SITUATION-2g':{
    "titulo": "More rigorous monitoring is performed for higher priority assets",
    "aclaracion": """Monitoring requirements defined in SITUATION-2c are enhanced to include consideration of asset-level risks identified through risk management activities, so that more rigorous monitoring is done for higher risk assets (such as assets deemed important to delivery of the function, safety systems, and assets containing sensitive information assets). In the context of this practice, more rigorous describes an approach that is complete and comprehensive, includes coverage of all key controls, is regularly reviewed and adjusted based on environmental changes, and is persistent and continuous (rather that intermittent and discrete.).

For example, the organization may establish requirements to monitor access logs for assets containing sensitive data. Organizations that have very mature monitoring capabilities with no opportunity for further implementation of this practice as written should consider a response of fully implemented."""
},
        'SITUATION-2h':{
    "titulo": "Risk analysis information (RISK-3d) is used to identify indicators of anomalous activity",
    "aclaracion": """Logging activities (SITUATION-1a, SITUATION-1b) and monitoring and analysis requirements (SITUATION-2c) are enhanced to incorporate relevant information from risk analysis activities (RISK-3d). Monitoring staff regularly review the risk analysis information and either modify existing indicators of anomalous activity or develop additional ones based on updates regarding threats, vulnerabilities, and identified risks."""
},
        'SITUATION-2i':{
    "titulo": "Indicators of anomalous activity are evaluated and updated periodically and according to defined triggers, such as system changes and external events",
    "aclaracion": """Indicators of anomalous activity are reviewed for effectiveness and updated as needed by monitoring staff to ensure they are still meeting the defined monitoring requirements and stakeholder information needs. The review and update should be conducted at a frequency set by the organization that ensures indicators are up to date based on the organization’s risk information.

For example, organizations can monitor publicly available sources (e.g., National Vulnerability Database (NVD), CISA Central, and CERT/CC) to gain information on new vulnerabilities and exploits to identify new potential indicators of anomalous activity."""
},
        'SITUATION-3a':{
    "titulo": "Methods of communicating the current state of cybersecurity for the function are established and maintained",
    "aclaracion": """Methods for effectively communicating the current state of cybersecurity to relevant decision makers might include mechanisms (such as bulletin boards, big screen electronic dashboards, call trees, and satellite phones) and a common language and defined terms for describing cybersecurity information (such as threat levels). These should be regularly evaluated and updated as needed to ensure that they continue to be effective in expressing all cybersecurity conditions."""
},
        'SITUATION-3b':{
    "titulo": "Monitoring data are aggregated to provide an understanding of the operational state of the function",
    "aclaracion": """Aggregation of monitoring data can be used to determine if the function is operating as expected, including access to shared network resources, bandwidth, and system access controls. The value of this data collection is enhanced by the creation of minimally acceptable and target operational metrics for critical system components, allowing for immediate identification of suboptimal situations and potential degradation of the function. Monitoring data to be aggregated may come from many sources, including those outside of the function in scope for the self-evaluation."""
},
        'SITUATION-3c':{
    "titulo": "Relevant information from across the organization is available to enhance situational awareness",
    "aclaracion": """In addition to data collected through monitoring, processes are in place to collect relevant information that may add detail or clarity to situational awareness, or helps to corroborate multiple sources of similar information. Relevant information can include after-action reports from incidents, calls to help desks about suspicious activity, and reports and statistics on phishing attempts. Situational awareness is more complete when it uses multiple sources of information."""
},
        'SITUATION-3d':{
    "titulo": "Situational awareness reporting requirements have been defined and address timely dissemination of cybersecurity information to organization-defined stakeholders",
    "aclaracion": """Situational awareness reporting requirements should define the development, delivery, and maintenance of situational awareness communications needed for each type of stakeholder. For example, situational awareness communications to law enforcement will differ significantly from those to the board of directors. The plan should address near-term development and delivery and should be adjusted with some regularity in response to new or changing needs and from the assessment of the effectiveness of communications activities.

These are examples of stakeholders for situational awareness reporting:

● organizational leaders
● cybersecurity program leadership and team members
● individuals across the organization for whom a cybersecurity incident would have an impact
● information sharing and analysis centers
● government entities
● law enforcement
● connected organizations
● vendors
● sector organizations (such as trade associations)
● regulators

These are examples of situational awareness reporting requirements:

● the frequency and timing of communications
● special controls over communications (e.g., encryption or secured communications) that are appropriate for some stakeholders
● resources that will be required
● internal and external resources that are involved in supporting the communications process
● internal and external points of contact by role
● communication methods and channels to be used
● The assets, people, and systems (including external systems such as cellular networks) that may be unavailable during response and what backup resources may be needed"""
},
        'SITUATION-3e':{
    "titulo": "Relevant information from outside the organization is collected and made available across the organization to enhance situational awareness",
    "aclaracion": """In addition to data collected through monitoring and internal information sources, processes are in place to collect information from external organizations that may add detail or clarity to situational awareness. For example, staff may monitor and collect information from a number of resources that provide reliable cybersecurity information, such as forums, vendors, InfraGard, ISACs, and CISA Central. External data is analyzed prior to sharing to ensure shared information is relevant and useful to recipients and to highlight specific areas for attention. The situational awareness information is then shared with appropriate stakeholders such as organizational leadership, incident response personnel, and asset owners."""
},
        'SITUATION-3f':{
    "titulo": "A capability is established and maintained to aggregate, correlate, and analyze the outputs of cybersecurity monitoring activities and provide a near-real-time understanding of the cybersecurity state of the function",
    "aclaracion": """Aggregation of monitoring data typically involves the use of advanced monitoring tools, such as security information and event management (SIEM) systems, to aggregate system logs and network data to enable a more holistic analysis of the environment. While not a requirement for implementation of this practice, organizations may consider aggregation of monitoring data from across functions. Similar to aggregation within a function, sharing and analysis of monitoring data across functions within an organization provides more comprehensive awareness of the organization’s operational state and cybersecurity state. This may require implementation of methods to summarize or otherwise simplify the information presented to those reviewing aggregated audit logs (e.g., report reduction)."""
},
        'SITUATION-3g':{
    "titulo": "Predefined states of operation are documented and can be implemented based on the cybersecurity state of the function or when triggered by activities in other domains",
    "aclaracion": """Predefined states of operation are distinct operating modes (which typically include specific IT and OT configurations as well as alternate or modified procedures) that have been designed and implemented for the function and can be invoked by a manual or automated process in response to an event, a changing risk environment, or other sensory and awareness data to provide greater safety, resilience, reliability, and/or cybersecurity.

Defining predefined states of operation typically requires use of detailed architectures or topologies, documentation and detailed understanding of your assets and their priorities (ASSET-1c, ASSET-1d), categories (ASSET-2c, ASSET-2d), and attributes (ASSET-1e, ASSET-2e).

The defined states might include criteria for invoking the state, such as who has the authority to trigger a state change in either direction, checklists that must be completed before moving from a degraded state to an operational state, how long the organization can survive in a particular state, or how the organization will conduct monitoring to determine when the criteria are met. Information from monitoring activities is used to trigger decisions about invoking the predefined states of operation.

For example, if monitoring activities indicate an outage, this might trigger a manual process in which some analysis is done that determines that not all operations can be supported, specific decision makers must sign off on temporarily curtailing nonessential operation, and a predefined state is invoked in which certain assets are shut down.

Other situations might make use of an automated process. For example, based on threat intelligence received through monitoring activities (SITUATION-3f), a ruleset triggers an upgrade of the threat level, which triggers invocation of a predefined state that shuts down critical assets. Another example of predefined states of operations could be limiting communications between IT and OT environments during a cybersecurity incident.

As another example, high-risk situations may be identified that warrant additional logging, such as a safety-related emergency that requires an immediate elevation of access privileges, but may also increase the verbosity of logging on affected devices."""
},
        'SITUATION-4a':{
    "titulo": "Documented procedures are established, followed, and maintained for activities in the SITUATION domain",
    "aclaracion": """The activities in the SITUATION domain are formally documented in some way (such as standard operating procedures, process flow diagrams, RACI charts, and swim lane diagrams). The activities are intentionally designed or described to serve the organization rather than being ad hoc. Documenting procedures helps ensure that they are repeatable and produce expected outcomes. The level of detail included in documentation should be a sufficient to enable consistent performance of domain activities by different people and new employees assuming relevant domain experience and sufficient on-board training.

Also, procedure documentation is made available to and is used by relevant personnel. The documentation is updated as needed to reflect changes in the organizational or operational environment. Additionally, organizations may consider including exceptions processes in documented procedures to ensure that the organization reacts appropriately to unexpected events or situations."""
},
        'SITUATION-4b':{
    "titulo": "Adequate resources (people, funding, and tools) are provided to support activities in the SITUATION domain",
    "aclaracion": """When determining the adequacy of resources, it may help to consider whether there are any SITUATION domain activities not currently being performed that the organization would perform if it had additional people, funding, or tools. An additional consideration may be whether the organization has implemented all practices it has targeted for implementation and whether additional resources are necessary to address potential gaps.

Adequate resources are provided in the form of people, funding, and tools to ensure that SITUATION domain practices can be performed as intended. The performance of this practice can be evaluated by determining whether any desired practices have not been implemented due to a shortage of resources.

These are examples of people involved in SITUATION domain activities:
• staff responsible for reviewing log data
• staff responsible for identifying relevant indicators of anomalous activity

These are examples of tools that might be used in SITUATION domain activities:
• security information and event management (SIEM) systems
• cybersecurity information collection methods, techniques, and tools
• electronic bulletin boards

Adequacy of resources should be determined on an ongoing basis through regular reviews of the domain program and reviews of domain resources in budgeting activities. It is a common point of concern that there is not enough time to complete cybersecurity program activities. This is addressed primarily through increasing staff and secondarily through increasing funding and tools.

When determining the adequacy of staff, also consider whether the cybersecurity program has sufficient capacity so that the individuals that make up the program can regularly attend training, implement and maintain tools, and respond to incidents while conducting day-to-day operations and meeting the cybersecurity objectives of the organization."""
},
        'SITUATION-4c':{
    "titulo": "Up-to-date policies or other organizational directives define requirements for activities in the SITUATION domain",
    "aclaracion": """Activities in the SITUATION domain receive documented guidance and direction from the organization in the form of policies or similar directives. Strategic business objectives drive the development of documented policies or other organizational directives to ensure activities support the accomplishment of the organization’s mission.

• Policies or other organizational directives for SITUATION activities may contain
• responsibility, authority, and ownership for performing SITUATION activities
• procedures, standards, and guidelines for SITUATION activities such as logging and monitoring, distribution of data (including distribution media, methods, and channels), and analyzing and deconflicting received cybersecurity information
• guidance about what situational awareness information can be or must be shared with appropriate stakeholders
• situational awareness reporting requirements
• requirements for the frequency of evaluating and updating indicators of anomalous activity
• methods for measuring adherence to policy, exceptions granted, and policy violations
• procedures for the granting and management of exceptions"""
},
        'SITUATION-4d':{
    "titulo": "Responsibility, accountability, and authority for the performance of activities in the SITUATION domain are assigned to personnel",
    "aclaracion": """The intent of this practice is that specific people (or people in specific roles) are held accountable for ensuring the achievement of expected results of SITUATION domain activities and that they are given the appropriate authority to act and to perform their assigned responsibilities.

These are examples of how to formalize responsibility and authority for SITUATION domain activities:
• defining roles and responsibilities in policies (see SITUATION-4c)
• developing position descriptions and conducting associated performance management activities
• including process tasks and responsibility for these tasks in position descriptions
• developing and implementing contractual instruments (including service level agreements) with external entities to establish responsibility and authority for performing SITUATION domain tasks on outsourced functions
• including SITUATION domain tasks in measuring performance of external entities against contractual instruments

Additionally, consider how the knowledge developed by personnel within this domain should be managed and shared. This includes determining what processes and tools should be used for knowledge sharing and identifying who will be responsible for making the best use of internal knowledge."""
},
        'SITUATION-4e':{
    "titulo": "Personnel performing activities in the SITUATION domain have the skills and knowledge needed to perform their assigned responsibilities",
    "aclaracion": """The organization must identify the skills and knowledge needed to perform SITUATION domain activities and identify skill and knowledge gaps in existing personnel. The organization can address gaps either by hiring qualified personnel or training existing personnel. It is important to note that managing and securing many technologies (such as virtualized or cloud-based environments) require specific training in specialized equipment and practices. Care should be taken to ensure that the level of skills and knowledge of personnel managing and securing specialized technologies is commensurate with the importance of and risk posed by those technologies.

Additionally, skill and knowledge assessments should be repeated as operational environments change over time.

For example, in the SITUATION domain, skills and knowledge are needed for
• tools, techniques, and methods used to collect, record, distribute, and protect monitoring data
• interpreting monitoring data and representing it in ways that are meaningful and appropriate for stakeholders
• collecting, compiling, and distributing other types of cybersecurity information

Additionally, consider how the knowledge developed by personnel within this domain should be managed and shared. This includes determining what processes and tools should be used for knowledge sharing and identifying who will be responsible for making the best use of internal knowledge."""
},
        'SITUATION-4f':{
    "titulo": "The effectiveness of activities in the SITUATION domain is evaluated and tracked",
    "aclaracion": """The organization should measure the performance of SITUATION activities to ensure they are being performed as described in plans, policies, and procedures for the SITUATION domain. Appropriate metrics should be developed and collected to detect deviations in performance and measure the extent to which SITUATION domain activities are achieving their intended purpose."""
},})

raw_descripcion_c2m2.update({
        'RESPONSE-1a':{
    "titulo": "Detected cybersecurity events are reported to a specified person or role and documented, at least in an ad hoc manner",
    "aclaracion": """Establish a collection point for reporting actual or suspected cyber events, such as a help desk. Contact information for that person, role, or group should be made known to all of the function’s stakeholders. The contact should be someone who has knowledge of cybersecurity practices and issues and who can accurately document reported event information and possibly even do basic troubleshooting. Alternatively or additionally, events might be reported via an internal system such as a virtual help desk on an intranet."""
},
        'RESPONSE-1b':{
    "titulo": "Criteria are established for cybersecurity event detection (for example, what constitutes a cybersecurity event, where to look for cybersecurity events)",
    "aclaracion": """The organization should define cybersecurity event detection criteria that specify what distinguishes cybersecurity events from the multitude of other events. These criteria should relate to the cybersecurity requirements of the IT, OT, and information assets important for the delivery of the function. They allow the organization to focus valuable resources (people, tools, etc.) on events that may potentially affect the productivity of those assets. Regarding "where to look for cybersecurity events," be sure to consider potential events originating from third parties such as cloud resource providers."""
},
        'RESPONSE-1c':{
    "titulo": "Cybersecurity events are documented based on the established criteria",
    "aclaracion": """Anything that is an event according to the criteria defined in RESPONSE-1b should be documented in a consistent manner. The organization should decide what details about events should be documented to enable, for example, (1) decisions about declaring events to be incidents, (2) collection of data for any event metrics the organization might be tracking, and (3) correlation of event information, if the organization is doing that."""
},
        'RESPONSE-1d':{
    "titulo": "Event information is correlated to support incident analysis by identifying patterns, trends, and other common features",
    "aclaracion": """Event correlation may help identify issues that may be more serious than when events are considered independently. For example, brute force attacks can be obfuscated by conducting them from multiple machines, thereby circumventing traditional lockout rules.
for 3 or 5 failed logins from a single IP address. And the issue is recognized as a more serious issue only when taken in a larger context. Event correlation requires the comparison of two or more events and establishes potential relationships between events.

These are examples of correlation activities:
• Viewing and comparing separate events from the same information source
• Viewing and comparing separate events from different information sources
• Viewing and comparing events over time for common characteristics"""
},
        'RESPONSE-1e':{
    "titulo": "Cybersecurity event detection activities are adjusted based on identified risks and the organization’s threat profile (THREAT-2e)",
    "aclaracion": """Event detection is largely dependent on the degree to which there is broad awareness of the potential range of events that can affect the organization. One source that is useful for expanding the organization’s event awareness is risks that have been identified and are being addressed in the organization risk management process. (See RISK-2a.)

Alerts should be developed to function as early warning indicators for each risk or threat. To adjust event detection activities based on the organization’s threat profile, organizations should review the targeted assets, objectives, and attack methods that may be employed by threat actors and tune alerting accordingly. For example, if threat reporting indicates adversaries are targeting certain SCADA systems, existing alerts could be modified to trigger on anomalies that match aspects of that adversarial activity."""
},
        'RESPONSE-1f':{
    "titulo": "Situational awareness for the function is monitored to support the identification of cybersecurity events",
    "aclaracion": """Information collected through situational awareness activities is reviewed and used to help identify cybersecurity events. This information could be collected from multiple sources, including across functions within the organization and outside of the organization."""
},
        'RESPONSE-2a':{
    "titulo": "Criteria for declaring cybersecurity incidents are established, at least in an ad hoc manner",
    "aclaracion": """Criteria for declaring cybersecurity incidents are used to determine whether an event should be treated as an incident and the potential severity of the event. A ranking scale, such as high, medium, and low, may help to communicate incident severity to stakeholders and aid in prioritizing response actions to be taken.

Incident declaration criteria should be developed from experience and may partially be derived from risk evaluation criteria (such as impact thresholds) established as part of Risk Management domain activities. Criteria might be based on the type of event (such as unauthorized access), level of impact (e.g., local versus organization-wide), type of impact (internal systems versus critical external services), compliance obligations (internal-only versus reportable event), or mean time to recovery. For some events, the time between event detection and incident declaration may be immediate, requiring little additional analysis. In other cases, the organization may wish to leverage previously developed criteria to help guide incident declaration."""
},
        'RESPONSE-2b':{
    "titulo": "Cybersecurity events are analyzed to support the declaration of cybersecurity incidents, at least in an ad hoc manner",
    "aclaracion": """The analysis of cybersecurity events helps the organization gather additional information for event resolution and to assist in incident declaration, handling, and response. This analysis may consist of categorizing, correlating, and prioritizing events. Through analysis, the organization determines the type and extent of an event (e.g., physical versus technical), whether the event correlates to other events (to determine if they are symptomatic of a larger issue, problem, or incident), and in what order events should be addressed or assigned for incident declaration, handling, and response. Analysis also helps the organization to determine if the event needs to be escalated to other organizational or external staff (outside of the incident management staff) for additional analysis and resolution."""
},
        'RESPONSE-2c':{
    "titulo": "Cybersecurity incident declaration criteria are formally established based on potential impact to the function",
    "aclaracion": """Each organization has many unique factors that must be considered in determining when an event should be declared to be an incident. Through experience, an organization may have a baseline set of types of events that define standard incidents, such as a virus outbreak, unauthorized access to a user account, or a denial-of-service attack. However, in reality, incident declaration may occur on an event-by-event basis.

To guide the organization in determining when to declare an incident (particularly if incident declaration is not immediately apparent), the organization must define incident declaration criteria. Incident declaration criteria should include factors that indicate the potential impact to the function, such as:
• potential safety impacts
• functional impact (priority and scope of impacted assets)
• information impact (impact to information assets)
• recoverability from the incident (resources necessary to recover from the incident)
• the potential cause of the incident (malicious activity vs. unintentional actions)

Additionally, incident declaration criteria should consider impact to the organization’s cybersecurity goals, such as:
• potential financial loss
• number of customers affected
• outage of major IT system
• theft of customer information"""
},
        'RESPONSE-2d':{
    "titulo": "Cybersecurity events are declared to be incidents based on established criteria",
    "aclaracion": """The cybersecurity incident declaration criteria established according to RESPONSE-2c are used to determine whether an event should be declared to be an incident. Declaring an incident initiates the incident response activities in RESPONSE-3."""
},
        'RESPONSE-2e':{
    "titulo": "Cybersecurity incident declaration criteria are updated periodically and according to defined triggers, such as organizational changes, lessons learned from plan execution, or newly identified threats",
    "aclaracion": """To maximize the investment in the incident detection and response process, incident declaration criteria should be maintained to reflect an organization’s evolving risk tolerance and threat environment. Also, updating the criteria based on lessons learned in this process can help the organization to be more efficient and effective in dealing with future events."""
},
        'RESPONSE-2f':{
    "titulo": "There is a repository where cybersecurity events and incidents are documented and tracked to closure",
    "aclaracion": """Documenting and tracking ensure that an incident is properly progressing through the incident lifecycle and, most important, is closed when an appropriate response and post-incident review have been completed."""
},
        'RESPONSE-2g':{
    "titulo": "Internal and external stakeholders (for example, executives, attorneys, government agencies, connected organizations, vendors, sector organizations, regulators) are identified and notified of incidents based on situational awareness reporting requirements (SITUATION-3d)",
    "aclaracion": """Incidents that have been declared and that require a response must be communicated to stakeholders whose involvement is necessary in implementing, managing, and bringing to closure an appropriate and timely solution.

Event and incident notification should be guided by the reporting requirements defined in SITUATION-3d. Miscommunications or inaccurate information about organizational incidents can have dire effects that far exceed the potential damage caused by an incident itself. Therefore, the function must proactively manage communications when incidents are detected and throughout their life cycle."""
},
        'RESPONSE-2h':{
    "titulo": "Criteria for cybersecurity incident declaration are aligned with cyber risk prioritization criteria (RISK-3b)",
    "aclaracion": """Aligning incident declaration criteria with the risk criteria established in RISK-3b ensures that the organization is recognizing and addressing incidents that involve risks that the organization is particularly concerned about."""
},
        'RESPONSE-2i':{
    "titulo": "Cybersecurity incidents are correlated to identify patterns, trends, and other common features across multiple incidents",
    "aclaracion": """Correlation of incidents can be done through analysis, incident tracking tools, use of incident categories, and matching terms in logs. For example, system access logs can be checked for system authentication failures, and the IP addresses from those can be correlated with known malicious IP addresses gathered through intelligence sources."""
},
        'RESPONSE-3a':{
    "titulo": "Cybersecurity incident response personnel are identified and roles are assigned, at least in an ad hoc manner",
    "aclaracion": """Identify the roles and responsibilities necessary to perform cybersecurity incident response activities and ensure that staff are assigned to those roles and have the necessary skills. Staff should be provided sufficient autonomy and authority to carry out their duties. The organization may create job descriptions for cybersecurity incident response roles and responsibilities and keep track of skill gaps and gaps in the availability of staff so that suitable personnel can be hired as needed."""
},
        'RESPONSE-3b':{
    "titulo": "Responses to cybersecurity incidents are executed, at least in an ad hoc manner, to limit impact to the function and restore normal operations",
    "aclaracion": """Responding to an incident describes the actions the organization takes to prevent or contain the impact of an incident while it is occurring or shortly after it has occurred. The range, scope, and breadth of the response will vary widely depending on the nature of the incident. This may include potential incidents that may occur due to new vulnerabilities or technological advances that have a significant potential impact on the organization, such as vulnerabilities in commonly used technologies (e.g., MS17-010) and emerging technologies that would reduce the effectiveness of current cybersecurity controls (e.g., quantum computing). Incident response may be as simple as notifying users to avoid opening a specific type of email message or as complicated as having to implement service continuity plans that require relocation of services and operations to an off-site provider.

The actions related to incident response might include, for example, containing damage (e.g., by taking hardware or systems offline), communicating to asset owners about the incident, and developing and implementing corrective actions and controls."""
},
        'RESPONSE-3c':{
    "titulo": "Reporting of incidents is performed (for example, internal reporting, ICS-CERT, relevant ISACs), at least in an ad hoc manner",
    "aclaracion": """Cybersecurity incident response staff must know what incident information should be reported to various internal and external stakeholders, within what timeframe, and whether there are any constraints (such as legal review of the information to be shared). When possible, assign a single person responsibility for reporting an incident throughout its duration to keep messages consistent as the event evolves. Keep contact information for stakeholders up-to-date. Stakeholders may include personnel, such as public relations team members or legal representatives, that are not involved in the direct response to an incident but must be informed to support the sustainment of the organizational operations."""
},
        'RESPONSE-3d':{
    "titulo": "Cybersecurity incident response plans that address all phases of the incident lifecycle are established and maintained",
    "aclaracion": """The organization should create a well-structured and comprehensive plan describing incident management procedures so that response activities will be repeatable, will be performed at the same level of rigor during times of stress, and will have consistent outcomes. The organization may want to consult existing guidance or outside expertise for information about incident management best practices.

These are examples of incident response activities that might be described in the plan:
• containing damage;
• collecting evidence;
• communicating to stakeholders, including asset owners and incident owners;
• communicating with response team members - including backup or out of band communication methods;
• developing and implementing corrective actions and controls;
• implementing continuity and restoration plans or other emergency actions;
• conducting lessons learned reviews;
• the types of actions that should be avoided during response.

Activities should be included in the plan for all phases of the incident lifecycle (for example, triage, escalation, handling, communication, coordination, and closure). Incident response plans should be comprehensive enough to address the high-level categories of incidents that may affect the organization. Incident response plans should also address potential incidents that may occur due to new vulnerabilities or technological advances that have a significant potential impact on the organization, such as vulnerabilities in commonly used technologies (e.g., MS17-010) and emerging technologies that would reduce the effectiveness of current cybersecurity controls (e.g., quantum computing).

As part of incident response planning organizations may consider what legal agreements may be necessary in different types of response scenarios (e.g., authorization for a federal employee to review a system, agreements related to obtaining assistance from outside organizations) and whether performing legal review in advance is warranted. Additionally, as technology used to complete operational activities continues to shift to more mobile and off-premise options, organizations may consider whether the assets involved in an event will be physically available again and what remote response capabilities may be necessary."""
},
        'RESPONSE-3e':{
    "titulo": "Cybersecurity incident response is executed according to defined plans and procedures",
    "aclaracion": """The organization should execute incident response based on the defined plans and procedures. This may include responding to actual incidents or potential incidents due to major vulnerabilities.

The organization should consider whether adequate resources will be available to perform the roles identified in the plan. This may require engaging with others prior to an incident to develop requests for technical assistance with law enforcement and government entities, mutual aid agreements with peer organizations, or contracts and retainers with vendors. These agreements may be prepared in advance to allow for immediate activation when response is needed. Additionally, it may be useful to pre-clear access for individuals providing response to avoid delays that may be caused by badging, access provisioning, and mandatory trainings.

Following completion of response to an incident, the organization should conduct reviews or assessments to determine whether the defined plans and procedures are being followed effectively."""
},
        'RESPONSE-3f':{
    "titulo": "Cybersecurity incident response plans include a communications plan for internal and external stakeholders",
    "aclaracion": """Cybersecurity incident response activities may require the involvement of stakeholders from across the organization, such as public relations team members and legal representatives. These stakeholders may support activities to mitigate potential reputational harm during and after response to a cybersecurity incident. Organizations should consider the types of communication that may be necessary to keep internal and external stakeholder informed during recovery activities, for example, executives and management teams may need to be informed if specific actions are executed or if the incident response team determines an incident may cause reputational harm to the organization.

Be advised that organizations often have a crisis communications plan in place that is separate and distinct from cybersecurity incident response plans. In this case, the cybersecurity incidence response plan should make reference to and utilize the process defined in the crisis communications plan when executing incident communications to internal and external stakeholders. If such a plan exists, it may be considered an effective substitute for practice RESPONSE-3f but only if it is specifically referenced in the incident response plans."""
},
        'RESPONSE-3g':{
    "titulo": "Cybersecurity incident response plan exercises are conducted periodically and according to defined triggers, such as system changes and external events",
    "aclaracion": """Proper advanced planning can help an organization establish, document, and staff an incident management capability. Exercises that challenge the viability, accuracy, and completeness of an incident response plan should be part of the planning process. Exercises should be performed under conditions and at a frequency established by the organization. Scenario-based exercises covering multiple scenario types and including external crises (e.g., flood or pandemic) may be helpful in uncovering unexpected cybersecurity impacts that do not stem from cybersecurity incidents. The results of exercises should be documented, along with any relevant information about the organization’s level of preparedness to address incidents.

When planning for exercises, organizations should consider coordination with appropriate stakeholders (including third parties or vendors) for the different kinds of information, IT, and OT assets that may be within the scope for exercises such as virtualized assets, regulated assets, cloud assets, and mobile assets. A significant reliance on vendors during steady state operations may indicate an increased need for vendor support during incident response. Additionally, exercises provide an opportunity to identify and communicate the types of actions that should be avoided during response.

Finally, organizations may consider exercising exceptions to normal policies and procedures by including exceptions as part of the exercise scenario script."""
},
        'RESPONSE-3h':{
    "titulo": "Cybersecurity incident lessons-learned activities are performed and corrective actions are taken, including updates to the incident response plan",
    "aclaracion": """Define and implement activities for collecting lessons-learned input from incident response participants after significant incidents, such as hotwash sessions or submission of comments on a team wiki. Participants could provide feedback about how well the incident response plan was followed, any shortcomings in needed resources, and, overall, which incident response actions worked well and which didn’t. Make updates to the incident response plan based on lessons learned where appropriate.

Note that the term lessons learned is used in the common, general sense and not as related to definitions used in any specific regulation or guideline."""
},
        'RESPONSE-3i':{
    "titulo": "Cybersecurity incident root-cause analysis is performed and corrective actions are taken, including updates to the incident response plan",
    "aclaracion": """This might involve conducting a formal examination of the causes of the incident, the ways in which the organization responded to it, and the administrative, technical, and physical control weaknesses that may have allowed the incident to occur. The organization can employ commonly available techniques (such as cause-and-effect diagrams) to perform root-cause analysis as a means of potentially preventing future incidents of similar type and impact. Any needed improvements identified through these activities should be made, such as updating the incident response plan or adjusting protection strategies and controls. This type of analysis may also identify higher-level issues within the organization and result in changes to activities in other domains, such as the cyber risk strategy, vulnerability management procedures, or the threat analysis process.

Note that the terms root-cause analysis and corrective action are used in the common, general sense and not as related to definitions used in any specific regulation or guideline.

Exceptions to policies implemented during response to an incident should be reviewed following recovery for their impact to the cybersecurity control environment (i.e., moving control center operations from on-site only to remote)

Procedures for managing exceptions should include requirements for evaluating changes following return to normal operations including whether changes should remain in place. Additional scrutiny may be valuable for specific change types such as new devices, new applications and changes to access permissions."""
},
        'RESPONSE-3j':{
    "titulo": "Cybersecurity incident responses are coordinated with vendors, law enforcement, and other external entities as appropriate, including support for evidence collection and preservation",
    "aclaracion": """An event may become an organizational incident that has the potential to be a violation of local, state, or federal rules, laws, and regulations. This is often not known early in the investigation of an event, so the organization must be vigilant in ensuring that all event and incident evidence is handled properly in case an eventual legal issue, civil or criminal, is raised.

To properly collect, document, and preserve evidence, the organization must have processes for these activities, and the processes must be known to all staff who are involved in any aspect of the incident life cycle. Because it is unpredictable whether an event or incident will result in legal action, an organization must also consider early involvement of legal and possibly law enforcement staff in the incident identification and analysis process to avoid problems with evidence retention, destruction, and tampering.

Note that “other external entities” may include third parties such as cloud resource providers."""
},
        'RESPONSE-3k':{
    "titulo": "Cybersecurity incident response personnel participate in joint cybersecurity exercises with other organizations",
    "aclaracion": """If possible, incident response personnel should participate in joint cybersecurity exercises to become familiar with the entities and individuals they would need to work with in a real-world incident, gain experience in response activities, possibly identify deficiencies in internal response plans, and share their knowledge and experience with others in the community. One example of a joint exercise in the Electric Sector is the Grid Security Exercise (GridEx), the Department of Energy’s annual two-day exercise."""
},
        'RESPONSE-3l':{
    "titulo": "Cybersecurity incident responses leverage and trigger predefined states of operation (SITUATION-3g)",
    "aclaracion": """Effective response requires detailed, in-advance planning for a range of potential threats and incidents. SITUATION-3g defines “predefined states of operation” and describes how they can be used to ensure responses are specific, measured, and appropriate for the level of operational impact of the incident. A typical example of this approach is to have a plan for minimizing network usage to critical systems in the case of degraded network service. Another example is having a game plan ready to shift to a known good state if it becomes apparent that your critical operational data has been corrupted."""
},})

raw_descripcion_c2m2.update({
        'RESPONSE-4a':{
    "titulo": "Continuity plans are developed to sustain and restore operation of the function if a cybersecurity event or incident occurs, at least in an ad hoc manner",
    "aclaracion": """Continuity plans contain descriptions of the actions the organization will take to sustain and restore operation of the function if a disruption occurs (such as failing over to redundant facilities or initiating manual procedures) and key roles that must be involved. They are generally focused on managing the organizational consequences of disruption based on a range of potential events that can cause disruption. Continuity plans address the most critical business functions of the organization to ensure they continue during different types of emergencies. Organizations may also consider how secure shutdown will be performed as part of continuity planning."""
},
        'RESPONSE-4b':{
    "titulo": "Data backups are available and tested, at least in an ad hoc manner",
    "aclaracion": """This practice is fundamental to restoring operations in the event of data loss or hardware failure. The organization makes accessible, at least in an ad hoc manner, backups of information assets. When identifying information assets to be backed up, organizations should consider data that resides on different types of IT and OT assets, such as virtualized assets, regulated assets, cloud assets, Bring Your Own Device (BYOD) assets, assets managed by a third party, field assets, and mobile assets. Testing is performed for backups to help ensure they are viable and available when needed. Strategies for performing and managing backups should be based on risk to the function or the organization. This practice initiates a progression of practices that continue in MIL2 and are focused on data backups.

Backups of information assets may include:
• operational data
• set points
• configuration files
• storage locations
• copies of important configuration baselines, golden images, hard disk images, and virtual machine images

Backup procedures typically include:
• frequency standards
• retention periods
• authorized storage locations and methods
• encryption and protection requirements; testing standards"""
},
        'RESPONSE-4c':{
    "titulo": "IT and OT assets requiring spares are identified, at least in an ad hoc manner",
    "aclaracion": """This practice is fundamental to restoring operations in the event of asset loss or failure. The organization identifies, at least in an ad hoc manner, IT and OT assets for which spares may be needed. This practice initiates a progression of practices that continue in MIL2 and are focused on spare or redundant assets.

These are examples of spare or redundant IT and OT assets:
• switches
• routers
• controllers
• sensors
• virtualized assets
• systems on which assets rely, such as communications networks"""
},
        'RESPONSE-4d':{
    "titulo": "Continuity plans address potential impacts from cybersecurity incidents",
    "aclaracion": """Continuity plans address the most critical business functions of the organization to ensure they continue during different types of emergencies. Therefore, to help ensure that continuity plans cover all the actions that need to be taken when certain types of cyber incidents occur, identify types of incidents that might realistically happen to your organization and cause significant disruption. Sources of information may include threat profile information, past incidents, current attack trends, vulnerability information, and cybersecurity alerts. Analysis techniques such as research, brainstorming, subject matter expert interview, and threat modeling may then be applied to identify the likely impacts of those incidents. Impact descriptions should name specific assets that would be affected by each type of incident. Develop as many continuity plans as needed to describe the actions that would need to be taken to deal with potential impacts and sustain operations during the disruption."""
},
        'RESPONSE-4e':{
    "titulo": "The assets and activities necessary to sustain minimum operations of the function are identified and documented in continuity plans",
    "aclaracion": """Although organizations perform many activities in support of and related to the delivery of the function, during times of disruption minimum operations can often be performed with a smaller set of those activities. By identifying the subset of critical activities needed to support minimum operations, the organization can prioritize response activities and focus resources on restoring the assets that support those activities first.

Function leaders must first decide what constitutes “minimum operations.” They might do this by identifying the operations that most directly affect the ability to achieve the function’s primary mission, or which operations their highest priority customers depend on. IT and OT operations teams should then identify which systems, technologies, data, staff, and processes are associated with maintaining those operations at normal functionality (including any dependencies on external functions or entities). IT and OT teams can then determine how minimum operations could be sustained in different types of degraded conditions (for example, if certain databases, staff, or external data feeds that the operations depend on are not available).

Additionally, organizations should consider what sustaining minimum operations may require in different situations. For example, in a pandemic situation where sudden wide-spread remote work is necessary, individuals may not have physical access to high-priority equipment."""
},
        'RESPONSE-4f':{
    "titulo": "Continuity plans address IT, OT, and information assets that are important to the delivery of the function, including the availability of backup data and replacement, redundant, and spare IT and OT assets",
    "aclaracion": """Developers of continuity plans should leverage asset inventory and prioritization information (ASSET-1 and ASSET-2 practices) to ensure that continuity plans cover all assets important to the delivery of the function. Details about backups and spares for those assets should be included in the plans, including virtualized asset backups and snapshots captured for recovery purposes. Organizations that are depending on the cloud as a backup location either for on-premise data or cloud data should consider the impact of a cloud event, incident, or vulnerability on the availability of backups."""
},
        'RESPONSE-4g':{
    "titulo": "Recovery time objectives (RTOs) and recovery point objectives (RPOs) for assets that are important to the delivery of the function are incorporated into continuity plans",
    "aclaracion": """Continuity plans should include information to enable prioritization of assets for recovery in an incident. Inputs to development of RTOs and RPOs include the cost of recovery from an incident, the potential cost of downtime or lost data, regulatory requirements, operational requirements, and recovery solution cost. Where RTOs and RPOs have been defined for any assets important to the delivery of the function, they should be included in any continuity plans that contain recovery steps for those assets."""
},
        'RESPONSE-4h':{
    "titulo": "Cybersecurity incident criteria that trigger the execution of continuity plans are established and communicated to incident response and continuity management personnel",
    "aclaracion": """A link should be established between incident response and continuity activities. Determine the conditions under which a continuity plan must be executed and ensure that the incident response personnel and owners of continuity plans understand these conditions."""
},
        'RESPONSE-4i':{
    "titulo": "Continuity plans are tested through evaluations and exercises periodically and according to defined triggers, such as system changes and external events",
    "aclaracion": """Testing is often the only opportunity for an organization to know whether the plans meet their stated objectives. Testing should be conducted in a controlled environment. The testing program and standards should be enforced to ensure consistency and the ability to interpret results at the organizational level.

Standards for continuity testing can include:
• types of tests (e.g., walkthroughs, tabletops, dependency testing, testing backups and spares)
• required test components
• quality assurance standards
• involvement and commitment of plan stakeholders
• reporting standards
• measurement standards
• test plan maintenance

Testing of backup and storage and related procedures should be done to ensure they are meeting the requirements of the function. Periodic testing of the organization’s backup and storage procedures helps ensure continued validity as operational conditions change. Additionally, organizations should consider coordination with appropriate stakeholders for the different kinds of IT, OT, and information assets that may be within the scope for exercises such as virtualized assets, regulated assets, cloud assets, and mobile assets."""
},
        'RESPONSE-4j':{
    "titulo": "Cybersecurity controls protecting backup data are equivalent to or more rigorous than controls protecting source data",
    "aclaracion": """Ensure that the controls that are being used to protect backup data are at least equivalent to the controls that protect the source data. The organization should select controls that are designed to meet cybersecurity requirements (ARCHITECTURE-1f). The organization may require backup data to have more rigorous cybersecurity controls such as data integrity monitoring or using write once, read many (WORM) technology to prevent modification of data."""
},
        'RESPONSE-4k':{
    "titulo": "Data backups are logically or physically separated from source data",
    "aclaracion": """Data backups are stored in a way that reduces or eliminates the risk that a cyber attack that results in alteration or destruction of data could also result in alteration or destruction of that data’s backups."""
},
        'RESPONSE-4l':{
    "titulo": "Spares for selected IT and OT assets are available",
    "aclaracion": """The organization makes accessible or has procedures to obtain spare or redundant IT and OT assets (as identified in RESPONSE-4c). Testing and routine maintenance (such as patching and configuration updates) are performed for spares and redundancies to help ensure they are viable and available when needed.

These are examples of spare or redundant IT and OT assets:
• switches
• routers
• controllers
• sensors
• virtualized assets
• systems on which assets rely, such as communications networks"""
},
        'RESPONSE-4m':{
    "titulo": "Continuity plans are aligned with identified risks and the organization’s threat profile (THREAT-2e) to ensure coverage of identified risk categories and threats",
    "aclaracion": """When developing continuity plans, the organization should review the function’s risk categories and threat profile to help ensure that continuity plans are developed for all potential types of cyber incidents. To align continuity planning with the threat profile, organizations should review the targeted assets, objectives, and attack methods that may be employed by threat actors and adjust continuity scenarios to address potential impacts from cybersecurity threats. For example, the threat profile might describe a feasible scenario in which manufacturing control systems are compromised and destructive malware is deployed that causes physical damage to specialized manufacturing equipment. A continuity plan would be developed that contained all the actions necessary to recover the control systems, initiate repair or replacement of the manufacturing equipment affected, and sustain manufacturing operations as much as possible during the disruption."""
},
        'RESPONSE-4n':{
    "titulo": "Continuity plan exercises address higher priority risks",
    "aclaracion": """The organization should use information about prioritized risks as determined in RISK-3a to create specific scenarios for which the continuity plans should be tested."""
},
        'RESPONSE-4o':{
    "titulo": "The results of continuity plan testing or activation are compared to recovery objectives, and plans are improved accordingly",
    "aclaracion": """Both continuity plan testing and activation of plans in actual incidents can provide insight about whether plans work as intended. After either a test or an activation of a plan, results should be compared with the plan’s recovery objectives, including any defined RTOs and RPOs. Areas where objectives could not be met should be recorded and strategies developed to review and revise the plan. Improvements to the testing process and plans should also be identified, documented, and incorporated into future tests.

Continuity plan testing and activation may also reveal needed improvements due to
• lack of sufficient resources
• lack of appropriate resources
• training gaps for plan staff and stakeholders
• plan conflicts (if multiple plans are tested simultaneously)
• infrastructure shortcomings"""
},
        'RESPONSE-4p':{
    "titulo": "Continuity plans are periodically reviewed and updated",
    "aclaracion": """The testing and execution of service continuity plans are two sources of potential updates to plans. However, a dynamic operating environment, sources of new threats and risks, and changes such as those in staff, geographical location, and relationships with external entities can require changes to service continuity plans and their corresponding test plans.

These are examples of conditions that may result in changes to continuity plans:
• identification of new vulnerabilities, threats, and risks
• changes to IT, OT, or information assets
• relocation of facilities
• changes in an asset’s protective controls
• changes in the plan’s stakeholders, including external entities and public agencies"""
},
        'RESPONSE-5a':{
    "titulo": "Documented procedures are established, followed, and maintained for activities in the RESPONSE domain",
    "aclaracion": """The activities in the RESPONSE domain are formally documented in some way (such as standard operating procedures, process flow diagrams, RACI charts, swim lane diagrams, or similar documentation). The activities are intentionally designed or described to serve the organization rather than being ad hoc. Documenting procedures helps ensure that they are repeatable and produce expected outcomes. The level of detail included in documentation should be a sufficient to enable consistent performance of domain activities by different people and new employees assuming relevant domain experience and sufficient on-board training.

Also, procedure documentation is made available to and is used by relevant personnel. The documentation is updated as needed to reflect changes in the organizational or operational environment. Additionally, organizations may consider including exceptions processes in documented procedures to ensure that the organization reacts appropriately to unexpected events or situations.

When responding to an incident, or otherwise operating in an abnormal state, it is more likely that exceptions to normal business practices will be necessary. Planning for procedural flexibility increases operational resilience when unexpected situations occur. Incident response planning can support this by helping to define potential operating states that may occur as part of potential crises and reviewing policy from the perspective of operations through different types of crises.

Additionally, defining explicit exception processes further supports flexibility and resilience. Exception process should include after action reviews of exceptions and their impact on security following a return to a normal operating state."""
},
        'RESPONSE-5b':{
    "titulo": "Adequate resources (people, funding, and tools) are provided to support activities in the RESPONSE domain",
    "aclaracion": """When determining the adequacy of resources, it may help to consider whether there are any RESPONSE domain activities not currently being performed that the organization would perform if it had additional people, funding, or tools. An additional consideration may be whether the organization has implemented all practices it has targeted for implementation and whether additional resources are necessary to address potential gaps.

Adequate resources are provided in the form of people, funding, and tools to ensure that RESPONSE domain practices can be performed as intended. The performance of this practice can be evaluated by determining whether any desired practices have not been implemented due to a shortage of resources.

These are examples of people involved in RESPONSE domain activities:
• cybersecurity, business continuity, and IT operations officers, directors, and managers
• staff responsible for training and skill development
• staff responsible for designing and performing cybersecurity awareness activities

These are examples of tools that might be used in RESPONSE domain activities:
• a performance management system that supports establishing performance goals and objectives and evaluating performance against them
• job description templates that reflect standard resilience obligations, roles, and responsibilities, required skills, and specific job requirements (e.g., certifications)
• methods for delivering awareness and training materials, such as user on-demand training
• tools for tracking awareness and training course attendance

Adequacy of resources should be determined on an ongoing basis through regular reviews of the domain program and reviews of domain resources in budgeting activities. It is a common point of concern that there is not enough time to complete cybersecurity program activities. This is addressed primarily through increasing staff and secondarily through increasing funding and tools.

When determining the adequacy of staff, also consider whether the cybersecurity program has sufficient capacity so that individuals integrated into the program can regularly attend training, implement and maintain tools, and respond to incidents while conducting day-to-day operations and meeting the cybersecurity objectives of the organization."""
},
        'RESPONSE-5c':{
    "titulo": "Up-to-date policies or other organizational directives define requirements for activities in the RESPONSE domain",
    "aclaracion": """Activities in the RESPONSE domain receive documented guidance and direction from the organization in the form of policies or similar directives. Strategic business objectives drive the development of documented policies or other organizational directives to ensure activities support the accomplishment of the organization’s mission.

Policies or other organizational directives for RESPONSE domain activities may contain
• responsibility, authority, and ownership for performing RESPONSE activities
• procedures, standards, and guidelines for RESPONSE activities such as detecting, logging, reporting, and tracking events, collecting and preserving evidence, triaging events, declaring incidents, and responding to incidents
• requirements for the frequency of updating cybersecurity incident declaration criteria
• criteria for notifying cybersecurity stakeholders of events and incidents
• methods for measuring adherence to policy, exceptions granted, and policy violations
• procedures for the granting and management of exceptions"""
},
        'RESPONSE-5d':{
    "titulo": "Responsibility, accountability, and authority for the performance of activities in the RESPONSE domain are assigned to personnel",
    "aclaracion": """The intent of this practice is that specific people (or people in specific roles) are held accountable for ensuring the achievement of expected results of RESPONSE domain activities and that they are given the appropriate authority to act and to perform their assigned responsibilities.

These are examples of how to formalize responsibility and authority for RESPONSE domain activities:
• defining roles and responsibilities in policies (see RESPONSE-4c)
• developing position descriptions and conducting associated performance management activities
• including process tasks and responsibility for these tasks in position descriptions
• developing and implementing contractual instruments (including service level agreements) with external entities to establish responsibility and authority for performing RESPONSE domain tasks on outsourced functions
• including RESPONSE domain tasks in measuring performance of external entities against contractual instruments

Additionally, consider how the knowledge developed by personnel within this domain should be managed and shared. This includes determining what processes and tools should be used for knowledge sharing and identifying who will be responsible for making the best use of internal knowledge."""
},
        'RESPONSE-5e':{
    "titulo": "Personnel performing activities in the RESPONSE domain have the skills and knowledge needed to perform their assigned responsibilities",
    "aclaracion": """The organization must identify the skills and knowledge needed to perform RESPONSE domain activities and identify skill and knowledge gaps in existing personnel. The organization can address gaps either by hiring qualified personnel or training existing personnel. It is important to note that managing and securing many technologies (such as virtualized or cloud-based environments) require specific training in specialized equipment and practices. Care should be taken to ensure that the level of skills and knowledge of personnel managing and securing specialized technologies is commensurate with the importance of and risk posed by those technologies.

Additionally, skill and knowledge assessments should be repeated as operational environments change over time.

For example, in the RESPONSE domain, skills and knowledge are needed for
• event detection, reporting, and tracking, including service desk activities
• documenting and logging event reports
• collecting and preserving evidence
• technical analysis of events and incidents, including triage
• declaring incidents
• escalating and communicating incidents
• creating, managing, and deploying incident response teams"""
},
        'RESPONSE-5f':{
    "titulo": "The effectiveness of activities in the RESPONSE domain is evaluated and tracked",
    "aclaracion": """The organization should measure the performance of RESPONSE activities to ensure they are being performed as described in plans, policies, and procedures for the RESPONSE domain. Appropriate metrics should be developed and collected to detect deviations in performance and measure the extent to which RESPONSE domain activities are achieving their intended purpose."""
},})

raw_descripcion_c2m2.update({
        'THIRD-PARTIES-1a':{
    "titulo": "Important IT and OT third-party dependencies are identified (that is, internal and external parties on which the delivery of the function depends, including operating partners), at least in an ad hoc manner",
    "aclaracion": """Identify and maintain basic information about internal and external parties who may be required for continued performance of the function. Supplier dependencies, for example, might include IT service providers, incident response consultants, and equipment providers. Third parties may support the organization's IT or OT assets and operational activities. Such information should be maintained in a form that is available to those responsible for third-party risk management."""
},
        'THIRD-PARTIES-1b':{
    "titulo": "Third parties that have access to, control of, or custody of any IT, OT, or information assets that are important to delivery of the function are identified, at least in an ad hoc manner",
    "aclaracion": """Create and maintain a list that provides basic information identifying important internal and external parties that have access to, control of, or custody of any IT, OT, or information assets. For some third parties, such as corporate IT, these important relationships may be entirely internal."""
},
        'THIRD-PARTIES-1c':{
    "titulo": "A defined method is followed to identify risks arising from suppliers and other third parties",
    "aclaracion": """A defined method is planned in advance, clearly described, made definite, and standardized. Employing a defined method to identify risks arising from suppliers and other third parties will aid the organization's risk management processes in producing consistent outputs and better enable effective management of third party risk."""
},
        'THIRD-PARTIES-1d':{
    "titulo": "Third parties are prioritized according to established criteria (for example, importance to the delivery of the function, impact of a compromise or disruption, ability to negotiate cybersecurity requirements within contracts)",
    "aclaracion": """Prioritization of third parties establishes one or more subsets of entities on which the organization must focus its cybersecurity activities due to defined criteria, such as their importance to the delivery of the function or their role as a critical supplier. The prioritization and criteria should ensure that the prioritization scheme and the list of prioritized third parties are appropriate for the organization’s risk environment and tolerance. Failure to prioritize third parties may lead to inadequate protection of important assets and disproportionate attention and resources devoted to third parties with limited potential impact on the function."""
},
        'THIRD-PARTIES-1e':{
    "titulo": "Escalated prioritization is assigned to suppliers and other third parties whose compromise or disruption could cause significant consequences (for example, single-source suppliers, suppliers with privileged access)",
    "aclaracion": """When establishing prioritization criteria, the organization should consider situations where reliance upon a third party could be a single point of failure or the disruption of a third-party service could have significant impact on service delivery. For example, if the organization relies upon a single source for wide area network connectivity at a critical site, this would be a high-priority dependency because disruption of that supply would have the potential to cause significant organizational consequences."""
},
        'THIRD-PARTIES-1f':{
    "titulo": "Prioritization of suppliers and other third parties is updated periodically and according to defined triggers, such as system changes and external events",
    "aclaracion": """The organization should review prioritization of third parties to ensure that third parties that pose the greatest risk to the function receive adequate attention. This reevaluation of third-party priority may be driven by a defined timeframe or by defined triggers such as the acquisition of a product from a new vendor or open source information about the financial standing of a company."""
},
        'THIRD-PARTIES-2a':{
    "titulo": "The selection of suppliers and other third parties includes consideration of their cybersecurity qualifications, at least in an ad hoc manner",
    "aclaracion": """The cybersecurity qualifications for suppliers and other third parties might include, for example, maintaining a specified level of cybersecurity control implementation, previous cyber incidents involving the third party, background checks for personnel who have access to critical assets, and requirements for reporting breaches and other cybersecurity incidents."""
}
,
        'THIRD-PARTIES-2b':{
    "titulo": "The selection of products and services includes consideration of their cybersecurity capabilities, at least in an ad hoc manner",
    "aclaracion": """The cybersecurity requirements for products and services might include, for example, ability to disable certain functionality of a product, a clear understanding of components used in a product, and terms of service for a service that meet cybersecurity requirements."""
},
        'THIRD-PARTIES-2c':{
    "titulo": "A defined method is followed to identify cybersecurity requirements and implement associated controls that protect against the risks arising from suppliers and other third parties",
    "aclaracion": """Cybersecurity requirements should be identified according to a defined methodology that is effective and clear. The requirements should include the controls needed to secure the products and services to address cybersecurity risks arising from suppliers and other third parties identified in the RISK domain. Additional consideration should be given to third parties that are considered by the organization as high priority (THIRD-PARTIES-1c) because they supply, maintain, or operate critical software components that are essential to the operation of the function. The definition of a critical software component may vary widely depending on industry or critical infrastructure sector and may be informed by commonly used frameworks or control sets. For example, NIST provides a definition of critical software under Executive Order 14028 that some organizations may be required to adopt.

Cybersecurity controls should be implemented that reduce the risk that could stem from suppliers and other third parties. The organization may implement operational controls that restrict individuals from a third party such as a maintenance or janitorial service from accessing designed areas of a facility without escort. Technical controls may be necessary for third parties that supply a service like remote maintenance of an asset. The organization may also consider management controls like acquisitions strategies that obscure the end use of an asset.

The following are examples of the types of requirements to consider:
• controls and procedures for granting access to third parties
• specifications for the governance, protection, and destruction of data
• whether the supplier will be developing software, and if so what secure coding practices must be used
• the knowledge and skills needed to perform the responsibilities assigned to third parties
• cybersecurity training that may be necessary prior to granting access to third parties
• logging, log retention, and monitoring
• incident and vulnerability notification, mitigation, and response coordination including timelines and thresholds
• incident response and information sharing
• controls governing connections to organization systems by third parties
• whether a diversity of software, assets, and suppliers is necessary to lower the risk of broad exploitation of specific vulnerabilities

Sources of information for the development of cybersecurity requirements for suppliers include analysis of previous cyber events (internal, external and "near miss"), brainstorming with internal stakeholders, interviews with cybersecurity experts, industry threat alerts, vulnerability announcements, the results of internal control reviews, vulnerability assessments, penetration tests, and other research."""
},
        'THIRD-PARTIES-2d':{
    "titulo": "A defined method is followed to evaluate and select suppliers and other third parties",
    "aclaracion": """Using a defined method for evaluation and selection of third parties helps make that process consistent and repeatable. For example, a part of the defined method could describe how the organization will review supplier responses to requests for proposals (RFPs) to determine if the supplier meets the necessary requirements.

This may include consideration of cybersecurity qualifications, legal standing, financial wellbeing, and relationships to foreign governments. Sources of information may include attestations provided by third parties (e.g., attestation of the suitability and effectiveness of the cybersecurity control environment) and vetting based on track record, information from third party rating services, and open-source information."""
},
        'THIRD-PARTIES-2e':{
    "titulo": "More rigorous cybersecurity controls are implemented for higher priority suppliers and other third parties",
    "aclaracion": """Not all suppliers expose an organization to the same level of risk. Since contractually imposing specific cybersecurity requirements can result in increased costs, consideration should be taken to ensure cybersecurity requirements are proportional to potential risk. Additional consideration should be given to high priority suppliers (THIRD-PARTIES-1c) because they supply, maintain, or operate critical software components that are essential to the operation of the function. The definition of a critical software component may vary widely depending on industry or critical infrastructure sector and may be informed by commonly used frameworks or control sets. For example, NIST provides a definition of critical software under Executive Order 14028 that some organizations may be required to adopt. The organization should implement more rigorous cybersecurity controls if it is determined that the financial impact of a potential risk would be greater than the calculated cost of the risk."""
},
        'THIRD-PARTIES-2f':{
    "titulo": "Cybersecurity requirements (for example, vulnerability notification, incident-related SLA requirements) are formalized in agreements with suppliers and other third parties",
    "aclaracion": """Requirements in the form of contractual specifications provide the basis for formal agreements that are established to define and govern the relationships between the organization and the actions of external entities, including changes that relate to delivered products or services. For each third-party agreement, the organization should establish a detailed set of specifications that the third party must meet. These should include the cybersecurity requirements that the organization expects the third party to meet. It is important that these specifications be thorough, detailed, definitive, adequate for use as criteria when selecting external entities, suitable as language in agreements with external entities, and appropriate for use as a basis for monitoring the performance of the third party. Ideally, legal and technical staff will work closely together in the development of these requirements. For example, technical staff may face challenges regarding configuration management when there is shared responsibility for the operation of assets. The organization may consider using contract language to ensure responsibility is properly assigned for addressing configuration issues.

Agreement language can be used to specify expectations and requirements for vulnerability or incident notification, including timelines, whether notification is required prior to public disclosure, and communication mechanisms to be used. Such specifications are often documented in service level agreements (SLAs) that are included in requests for proposals (RFPs).

The agreement language should define what constitutes an event, incident, and vulnerability related to the delivery of the product or service. For example, a service outage in one region of the country that might affect other regions could be an event that the service provider should inform the organization about."""
},
        'THIRD-PARTIES-2g':{
    "titulo": "Suppliers and other third parties periodically attest to their ability to meet cybersecurity requirements",
    "aclaracion": """Agreements with suppliers and other third parties should require attestation that they meet cybersecurity requirements detailed in the agreement terms. Suppliers and third parties should initially attest to meeting these requirements before execution of the agreement, along with periodically attesting that they still meet the cybersecurity requirements. For key suppliers, additional validation of attestations may be considered. This may be performed through monitoring for incidents of note, information from third party rating services, and open-source information."""
},
        'THIRD-PARTIES-2h':{
    "titulo": "Cybersecurity requirements for suppliers and other third parties include secure software and secure product development requirements where appropriate",
    "aclaracion": """The organization should have a standard process for setting secure software and product development requirements for third parties. For suppliers that will be developing software, for example, determine and specify what secure design and coding practices are acceptable, such as the NIST Secure Software Development Framework (SSDF), Building Security In Maturity Model (BSIMM), and Open Web Application Security Project (OWASP). Secure product development requirements might prohibit use of specific components with known cybersecurity issues.

Additional consideration should be given to third parties that are considered by the organization as high priority (THIRD-PARTIES-1c) because they supply, maintain, or operate critical software components that are essential to the operation of the function. The definition of a critical software component may vary widely depending on industry or critical infrastructure sector and may be informed by commonly used frameworks or control sets. For example, NIST provides a definition of critical software under Executive Order 14028 that some organizations may be required to adopt.

This activity is related to the cybersecurity architecture activities associated with selecting vendors based on their secure software development practices (ARCHITECTURE-4b and ARCHITECTURE-4e)."""
},
        'THIRD-PARTIES-2i':{
    "titulo": "Selection criteria for products include consideration of end-of-life and end-of-support timelines",
    "aclaracion": """Third parties should be selected according to an organized and thorough process and according to explicit specifications and selection criteria. The selection process and criteria should be designed to ensure that the selected entity can fully meet the organization’s specifications as established. These criteria should include expected product life and product support periods."""
},
        'THIRD-PARTIES-2j':{
    "titulo": "Selection criteria include consideration of safeguards against counterfeit or compromised software, hardware, and services",
    "aclaracion": """Third parties should be selected according to an organized and thorough process and according to explicit specifications and selection criteria. The selection process and criteria should be designed to ensure that the selected entity can fully meet the organization’s specifications as established.

These criteria should include safeguards against counterfeit or compromised software, hardware, and services. For example:
- Will the supplier disclose the existence of all known methods for bypassing computer authentication in the procured product, often referred to as backdoors, and provide written documentation that all such backdoors created by the supplier have been permanently deleted from the system?
- Will the supplier provide summary documentation of the procured product’s security features and security-focused instructions on product maintenance, support, and reconfiguration of default settings?

For more examples of vendor procurement criteria that can be derived from procurement language, see the DOE Cybersecurity Procurement Language for Energy Delivery Systems."""
},
        'THIRD-PARTIES-2k':{
    "titulo": "Selection criteria for higher priority assets include evaluation of bills of material for key asset elements, such as hardware and software",
    "aclaracion": """The creation, manufacturing, and assembly of assets supplied by third-parties often comprise many sub-parts and sub-components sourced from other vendors and suppliers. Organizations that acquire these assets from third-parties may unknowingly inherit cyber risks that have not been identified or mitigated.

A bill of materials establishes and itemizes the source of sub-parts and sub-components for acquired assets, including their origin and any additional information that can help the organization establish a determination of inherited risk. Examples of these sub-parts and sub-components could be incorporating software routines from open source libraries as a component of a software build or the sourcing of parts in a security camera from a known hostile nation-state."""
},
        'THIRD-PARTIES-2l':{
    "titulo": "Selection criteria for higher priority assets include evaluation of any associated third-party hosting environments and source data",
    "aclaracion": """Third parties should be selected according to an organized and thorough process and according to explicit specifications and selection criteria. The selection process and criteria should be designed to ensure that the selected entity can fully meet the organization’s specifications as established.

For higher priority assets, these criteria should include the evaluation of associated third-party hosting environments and source data.

Hosting environments and source data can be significant sources of acquired risk. Hosting environments comprise many layers of products and services that are not always under the direct control of hosting providers and may pose unidentified risk to the organization. For example, these may include software packages, open-source code libraries, configurations, and other settings that were used to build a virtual machine that can be deployed in a cloud environment. Similar to a bill of materials, hosting environments should provide documentation of the use of these products and services so that an approximation of acquired risk can be established. In addition, this concept can extend to how hosting organizations store, process, and transmit organizational data. Evaluating the storage locations of data, where it is processed, how it is transmitted, and the controls employed is essential for identifying potential risks to the confidentiality, integrity, and availability of such data."""
},
        'THIRD-PARTIES-2m':{
    "titulo": "Acceptance testing of procured assets includes consideration of cybersecurity requirements",
    "aclaracion": """When the third party is responsible for producing or delivering assets to the organization, the monitoring process should include inspection/testing of the assets to ensure that they meet all stated specifications, including cybersecurity requirements.

For example, if there is a requirement to remove all software components that are not required for the operation and/or maintenance of the procured product (games, source code, unused drivers), upon receipt the product could be tested for the inclusion of these components."""
},
        'THIRD-PARTIES-3a':{
    "titulo": "Documented procedures are established, followed, and maintained for activities in the THIRD-PARTIES domain",
    "aclaracion": """The activities in the THIRD-PARTIES domain are formally documented in some way (such as standard operating procedures, process flow diagrams, RACI charts, and swim lane diagrams). The activities are intentionally designed or described to serve the organization rather than being ad hoc. Documenting procedures helps ensure that they are repeatable and produce expected outcomes. The level of detail included in documentation should be a sufficient to enable consistent performance of domain activities by different people and new employees assuming relevant domain experience and sufficient on-board training.

Also, procedure documentation is made available to and is used by relevant personnel. The documentation is updated as needed to reflect changes in the organizational or operational environment. Additionally, organizations may consider including exceptions processes in documented procedures to ensure that the organization reacts appropriately to unexpected events or situations."""
},
        'THIRD-PARTIES-3b':{
    "titulo": "Adequate resources (people, funding, and tools) are provided to support activities in the THIRD-PARTIES domain",
    "aclaracion": """When determining the adequacy of resources, it may help to consider whether there are any THIRD-PARTIES domain activities not currently being performed that the organization would perform if it had additional people, funding, or tools. An additional consideration may be whether the organization has implemented all practices it has targeted for implementation and whether additional resources are necessary to address potential gaps.

Adequate resources are provided in the form of people, funding, and tools to ensure that THIRD-PARTIES domain practices can be performed as intended. The performance of this practice can be evaluated by determining whether any desired practices have not been implemented due to a shortage of resources.

These are examples of people involved in THIRD-PARTIES domain activities:
• staff responsible for identifying and prioritizing existing suppliers and other third parties
• staff responsible for evaluating proposals and selecting third parties
• staff responsible for establishing formal agreements with third parties
• staff responsible for monitoring the performance of third parties to ensure they are meeting their cybersecurity requirements

These are examples of tools that might be used in THIRD-PARTIES domain activities:
• methods, techniques, and tools for identifying and prioritizing the list of third parties and keeping it up-to-date
• methods, techniques, and tools for identifying and managing risks due to third parties

Adequacy of resources should be determined on an ongoing basis through regular reviews of the domain program and reviews of domain resources in budgeting activities. It is a common point of concern that there is not enough time to complete cybersecurity program activities. This is addressed primarily through increasing staff and secondarily through increasing funding and tools.

When determining the adequacy of staff, also consider whether the cybersecurity program has sufficient capacity so that the individuals that make up the program can regularly attend training, implement and maintain tools, and respond to incidents while conducting day-to-day operations and meeting the cybersecurity objectives of the organization."""
},
        'THIRD-PARTIES-3c':{
    "titulo": "Up-to-date policies or other organizational directives define requirements for activities in the THIRD-PARTIES domain",
    "aclaracion": """Activities in the THIRD-PARTIES domain receive documented guidance and direction from the organization in the form of policies or similar directives. Strategic business objectives drive the development of documented policies or other organizational directives to ensure activities support the accomplishment of the organization’s mission.

Policies or other organizational directives for the THIRD-PARTIES domain activities may contain:
• responsibility, authority, and ownership for performing process activities
• procedures, standards, and guidelines for identifying and prioritizing suppliers and other third parties, managing operational risks resulting from third parties, and monitoring the performance of third parties
• procedures, standards, and guidelines for including cybersecurity requirements in supplier agreements
• requirements for the frequency of reviewing suppliers and other third parties for their ability to meet cybersecurity requirements
• methods for measuring adherence to policy, exceptions granted, and policy violations
• procedures for the granting and management of exceptions"""
},
        'THIRD-PARTIES-3d':{
    "titulo": "Responsibility, accountability, and authority for the performance of activities in the THIRD-PARTIES domain are assigned to personnel",
    "aclaracion": """The intent of this practice is that specific people (or people in specific roles) are held accountable for ensuring the achievement of expected results of THIRD-PARTIES domain activities and that they are given the appropriate authority to act and to perform their assigned responsibilities.

These are examples of how to formalize responsibility and authority for THIRD-PARTIES domain activities:
• defining roles and responsibilities in policies (see THIRD-PARTIES-3c)
• developing position descriptions and conducting associated performance management activities
• including process tasks and responsibility for these tasks in position descriptions
• developing and implementing contractual instruments (including service level agreements) with suppliers and other third parties to establish responsibility and authority for performing THIRD-PARTIES domain tasks on outsourced functions
• including THIRD-PARTIES domain tasks in measuring performance of third parties against contractual instruments

Additionally, consider how the knowledge developed by personnel within this domain should be managed and shared. This includes determining what processes and tools should be used for knowledge sharing and identifying who will be responsible for making the best use of internal knowledge."""
},
        'THIRD-PARTIES-3e':{
    "titulo": "Personnel performing activities in the THIRD-PARTIES domain have the skills and knowledge needed to perform their assigned responsibilities",
    "aclaracion": """The organization must identify the skills and knowledge needed to perform THIRD-PARTIES domain activities and identify skill and knowledge gaps in existing personnel. The organization can address gaps either by hiring qualified personnel or training existing personnel. It is important to note that managing and securing many technologies (such as virtualized or cloud-based environments) require specific training in specialized equipment and practices. Care should be taken to ensure that the level of skills and knowledge of personnel managing and securing specialized technologies is commensurate with the importance of and risk posed by those technologies.

Additionally, skill and knowledge assessments should be repeated as operational environments change over time.

For example, in the THIRD-PARTIES domain, skills and knowledge are needed for:
• identifying and prioritizing suppliers and other third parties
• tools, techniques, and methods used to identify, analyze, mitigate, and monitor operational risks resulting from third parties
• managing relationships with third parties
• monitoring the performance of third parties

Additionally, consider how the knowledge developed by personnel within this domain should be managed and shared. This includes determining what processes and tools should be used for knowledge sharing and identifying who will be responsible for making the best use of internal knowledge."""
},
        'THIRD-PARTIES-3f':{
    "titulo": "The effectiveness of activities in the THIRD-PARTIES domain is evaluated and tracked",
    "aclaracion": """The organization should measure the performance of THIRD-PARTIES activities to ensure they are being performed as described in plans, policies, and procedures for the THIRD-PARTIES domain. Appropriate metrics should be developed and collected to detect deviations in performance and measure the extent to which THIRD-PARTIES domain activities are achieving their intended purpose."""
},})

raw_descripcion_c2m2.update({
        'WORKFORCE-1a':{
    "titulo": "Personnel vetting (for example, background checks, drug tests) is performed at hire, at least in an ad hoc manner",
    "aclaracion": """Coordinate with Human Resources staff to ensure that credit checks, criminal background checks, drug tests, verifying credentials and previous employment, and possibly other vetting is performed. In certain cases, you may be able to accept a reciprocal background check from a previous employer (such as the federal government). Also, follow up on anything communicated by someone the candidate gave as a reference that raises concern about the candidate’s trustworthiness. The goal is to root out any evidence or indicators that the candidate could end up as an insider threat (e.g., financial instability, criminal history, suspicious or disruptive behavior in previous jobs, lies).

Vetting may be conducted internally by Human Resources staff or contracted to a vendor, but in either case must be done by personnel who understand all applicable laws and regulations. For outsourced positions, require vendors to perform equivalent vetting of any contractors who will have access to organizational assets."""
},
        'WORKFORCE-1b':{
    "titulo": "Personnel separation procedures address cybersecurity, at least in an ad hoc manner",
    "aclaracion": """Ensure that personnel who leave do not continue to have access to assets, especially those who have privileged access or access to financial data, PII, or intellectual property. Create procedures to remove, revoke, or disable access to all organizational assets as of the employee’s termination date. Start by identifying all of the employee’s accounts (including any accounts the employee has with third-party providers, such as company accounts with financial institutions), elevated access of any kind, such as admin or NERC-CIP, all devices in the employee’s possession, and all systems, data, and other assets to which the employee has access. Disable all accounts, remove access to all affected assets, remove remote access, and collect the employee’s devices, badge, tokens, hard-copy proprietary documents, company credit cards, etc. Coordinate with HR to establish the timing of events and who is responsible for what. For employees with privileged access or access to sensitive data, you may want to monitor their network activity to watch for any evidence of data exfiltration.

For personnel being terminated involuntarily, consider removing, revoking, or disabling all access to assets immediately upon informing the employee of the termination. Escort the employee from the premises immediately after making the announcement. You may also want to examine any systems or computers the employee used for any signs of data exfiltration or compromise."""
},
        'WORKFORCE-1c':{
    "titulo": "Personnel vetting is performed at hire and periodically for positions that have access to assets that are important to the delivery of the function",
    "aclaracion": """For staff who have privileged or trusted access to assets, the vetting described in WORKFORCE-1a (or some appropriate aspects of it) is performed not just at hire but periodically. Doing this helps the organization to discover whether any changes have occurred in the employee's behavior or circumstances that may raise new trust issues."""
},
        'WORKFORCE-1d':{
    "titulo": "Personnel separation and transfer procedures address cybersecurity, including supplementary vetting as appropriate",
    "aclaracion": """Potential risks arising from the transfer of personnel should be identified and procedures to mitigate those risks should be established and maintained. For staff who have privileged or trusted access to assets, managing access to and possession of these assets is extremely important for preventing potential disruptions or effects on the resilience of the function. When personnel change positions, their possession of and access to organizational assets (including their access privileges) should be re-evaluated and adjusted as needed. Reassignment of cybersecurity responsibilities may also need to be considered. Organizations may consider additional vetting for employees who transfer to a new position that presents greater risk to the organization."""
},
        'WORKFORCE-1e':{
    "titulo": "Personnel are made aware of their responsibilities for protection and acceptable use of IT, OT, and information assets",
    "aclaracion": """Employees and other users of the organization’s IT, OT, and information assets should be informed about their own responsibilities for the protection and acceptable use of those assets. The organization should define methods for clearly communicating responsibilities, such as periodic security awareness training and policies. For example, an acceptable use policy, for example, can establish the boundaries of acceptable behaviors when using the organization’s systems and data, such as disallowing password syncing and reuse across systems or using personal password vaults to commingle management of both personal and organizational passwords. Organizations may consider supplemental training for users who have access to IT, OT, and information assets with greater protection requirements.

To reinforce expectations of required protection of more sensitive IT, OT, and information assets, organizations may consider creating goals and objectives for users around protection requirements for these assets."""
},
        'WORKFORCE-1f':{
    "titulo": "Vetting is performed for all positions (including employees, vendors, and contractors) at a level commensurate with position risk",
    "aclaracion": """Vetting that is described in WORKFORCE-1a and WORKFORCE-1c should be performed for all positions and to a level that reflects the risk associated with each position. The level of risk associated with a position can be due to level of authority (such as CEO), level of responsibility (such as network administrator), or access to assets with significant cost, sensitivity, or criticality to the organization."""
},
        'WORKFORCE-1g':{
    "titulo": "A formal accountability process that includes disciplinary actions is implemented for personnel who fail to comply with established security policies and procedures",
    "aclaracion": """A disciplinary process is an essential administrative control for enforcing organizational resilience policies. Awareness of the disciplinary process provides staff an additional incentive to comply with the organization’s resilience policies and ensures fair and appropriate treatment in the event that wrongdoing is suspected. From the organization’s perspective, a formalized disciplinary process provides a preplanned response to suspected infractions of cybersecurity policy that is designed to address all relevant concerns while protecting the organization to the fullest extent possible.

The disciplinary process should be formalized and documented. It should ensure fair treatment of staff in compliance with all applicable regulations and agreements, protect the organization’s interests, and include a range of acceptable responses that correspond to the seriousness of the infraction.

Revise the disciplinary process as needed."""
},
        'WORKFORCE-2a':{
    "titulo": "Cybersecurity awareness activities occur, at least in an ad hoc manner",
    "aclaracion": """Conduct activities to improve personnel’s understanding of cyber risks, cybersecurity-related laws and regulations to which the organization is subject, and cybersecurity policies, procedures, and requirements. Topics can be general, for all personnel (such as event reporting), or specifically for certain roles (such as social engineering risks that affect financial services staff). All cybersecurity employees should be aware of the cybersecurity program strategy (PROGRAM-1a), so briefings about it should be included in awareness activities. Some awareness communications may be necessary with business partners, such as how PII is handled and how compliance with standards is achieved.

Cybersecurity awareness activities might include cybersecurity-focused emails from acknowledged experts, quarterly refreshers, lunch and learn sessions, posters, and a dedicated intranet site where news about current cybersecurity events and relevant articles, memos, alerts, etc. are posted.

These are examples of cybersecurity awareness topics: email phishing and other social engineering tactics; recognizing indicators of insider threats; event and incident identification; classification and handling of data; acceptable use policies; identity management, including cloud accounts; account authorities; remote connectivity; and mobile device security."""
},
        'WORKFORCE-2b':{
    "titulo": "Cybersecurity awareness objectives are established and maintained",
    "aclaracion": """Objectives for cybersecurity awareness activities are based on awareness needs that define the messages that need to be communicated regarding cybersecurity to staff and other internal and external stakeholders. For some topics, awareness needs may be consistent across the function’s entire population; for others, different stakeholders may have different awareness needs. All of these groups should be identified and their awareness needs documented.

Sources of awareness needs include:
• cybersecurity requirements that specify how assets are to be protected and sustained; organizational policies that attempt to enforce and reinforce acceptable behaviors or implement necessary controls across the enterprise, such as keeping payroll data confidential
• vulnerabilities under watch or that are being actively managed
• laws and regulations to which the organization is subject because of its industry, geographical location, or type of business
• maintaining security while using specific types of technology that pose increased cyber risk, such as email and mobile devices

Awareness needs are temporal and may change as a result of changes in technology, policy, strategy, and risks being managed. A routine process to maintain and update awareness needs should be put in place."""
},
        'WORKFORCE-2c':{
    "titulo": "Cybersecurity awareness objectives are aligned with the defined threat profile (THREAT-2e)",
    "aclaracion": """To align cybersecurity awareness objectives with the defined threat profile, analyze the threat profile to understand the targeted assets, objectives, and attack methods that may be employed by threat actors. This supports identification of the types and extent of awareness efforts necessary to address threats relevant to function. For example, if the threat profile includes a threat involving spear phishing, awareness content could be created on that topic."""
},
        'WORKFORCE-2d':{
    "titulo": "Cybersecurity awareness activities are conducted periodically",
    "aclaracion": """This practice builds on the cybersecurity awareness activities described in WORKFORCE-2a to include execution of these activities according to organizationally defined periods. For example, this may include awareness activities that are required as part of new employee onboarding, as well as annual refresher activities."""
},
        'WORKFORCE-2e':{
    "titulo": "Cybersecurity awareness activities are tailored to job role",
    "aclaracion": """Cybersecurity awareness activities may be tailored for specific jobs roles. For example, more advanced social engineering awareness training may be considered for higher risk roles, such as organizational leadership or roles that have the authority to approve financial transactions."""
},
        'WORKFORCE-2f':{
    "titulo": "Cybersecurity awareness activities address predefined states of operation (SITUATION-3g)",
    "aclaracion": """Cybersecurity awareness communications requirements should include providing information about predefined states of operation. For example, awareness communications could include information about when and why a shift from the normal state of operation to a high-security operating mode may be invoked in response to a declared cybersecurity incident of sufficient severity."""
},
        'WORKFORCE-2g':{
    "titulo": "The effectiveness of cybersecurity awareness activities is evaluated periodically and according to defined triggers",
    "aclaracion": """The organization should have a documented process to evaluate the effectiveness of awareness activities. Typically, assessing effectiveness is done by having employees fill out evaluations after awareness activities. It’s more challenging to evaluate the effectiveness of other awareness mechanisms such as posters or regular communications.

These are examples of methods that can be used to evaluate the effectiveness of awareness activities:
• questionnaires or surveys designed to measure people’s awareness of specific topics
• focus groups to elicit the level of awareness of a group of people after an awareness activity and to gather improvement recommendations
• selective interviews to inquire about awareness and any changes in behavior that may have occurred as a result of awareness activities
• behavioral measures to objectively evaluate shifts in behavior after an awareness activity—for example, evaluating the strength of passwords before and after a password-awareness activity
• observations, evaluations, and benchmarking activities conducted by external entities"""
},
        'WORKFORCE-3a':{
    "titulo": "Cybersecurity responsibilities for the function are identified, at least in an ad hoc manner",
    "aclaracion": """Identify the roles and activities needed to meet the needs of the function’s cybersecurity program. This would include typical cybersecurity roles such as security administrator, network administrator, and chief information security officer (or a similar role) and their assigned activities. Cybersecurity responsibilities are not restricted to traditional cybersecurity or IT roles. For example, operations engineers, human resources specialists, and procurement specialists typically have cybersecurity roles, and these roles may be performed by third parties. It may be useful to consider consulting industry best practices or frameworks, such as the NICE Cybersecurity Workforce Framework (NIST Special Publication 800-181) for help in identifying and describing fundamental cybersecurity responsibilities."""
},
        'WORKFORCE-3b':{
    "titulo": "Cybersecurity responsibilities are assigned to specific people, at least in an ad hoc manner",
    "aclaracion": """Assign personnel to the cybersecurity responsibilities identified in WORKFORCE-3a. These may be full-time roles or just a small set of responsibilities given to someone whose primary role is in a different area. The main goal is to ensure that some specific person (or persons) is accountable for each of the activities needed to implement the function’s cybersecurity program."""
},
        'WORKFORCE-3c':{
    "titulo": "Cybersecurity responsibilities are assigned to specific roles, including external service providers",
    "aclaracion": """Clearly assigning cybersecurity responsibilities to roles establishes expectations for the tasks that personnel in those roles will perform. These roles may be explicitly cybersecurity-focused (network administrator, help desk, CISO, etc.) or may be other roles that contribute to cybersecurity activities. These responsibilities should also be specified in formal agreements with external entities, such as Internet service providers, security as service providers, cloud service providers, and IT/OT service providers."""
},
        'WORKFORCE-3d':{
    "titulo": "Cybersecurity responsibilities are documented",
    "aclaracion": """Cybersecurity responsibilities should be clearly documented (in job descriptions or performance criteria, for example) so that staff members know their responsibilities and can plan their performance accordingly. The definition of cybersecurity responsibilities in the job description establishes the foundation for performance management and measurement of the staff member’s commitment to helping the organization sustain operational resilience."""
},
        'WORKFORCE-3e':{
    "titulo": "Cybersecurity responsibilities and job requirements are reviewed and updated periodically and according to defined triggers",
    "aclaracion": """Responsibilities and requirements for a job should be reviewed and updated on a predetermined basis, using one or more triggers such as time elapsed, personnel changes, and process changes. Those triggers ensure that the responsibilities and requirements of the role adapt to changes in organizational risk, organizational processes, or the threat landscape. Keeping job responsibilities and requirements up-to-date helps ensure that personnel have a clear understanding of the roles they play in the cybersecurity of the organization."""
},
        'WORKFORCE-3f':{
    "titulo": "Assigned cybersecurity responsibilities are managed to ensure adequacy and redundancy of coverage, including succession planning",
    "aclaracion": """Resource planning and analysis should be conducted to determine staffing requirements for cybersecurity activities. Periodic budgeting should ensure adequate funding for those requirements. Staffing needs should include training and availability of backup personnel, at least for critical tasks. Succession planning should involve higher level managers to identify potential successors and to ensure they are mentored and trained to take roles in the future contingent on vacancies that have not yet occurred."""
},})

raw_descripcion_c2m2.update({
        'WORKFORCE-4a':{
    "titulo": "Cybersecurity training is made available to personnel with assigned cybersecurity responsibilities, at least in an ad hoc manner",
    "aclaracion": """Ensure that personnel in assigned responsibilities in WORKFORCE-3b have the knowledge and skills needed to perform those responsibilities. Conduct cybersecurity training internally or include funding in the cybersecurity program budget for personnel to take training from vendors. If training is provided internally, it should be relevant to the types of activities identified in WORKFORCE-3a. Additionally, as noted in the help text for WORKFORCE-3a, cybersecurity responsibilities are not restricted to traditional cybersecurity or IT roles. For example, operations engineers, human resources specialists, and procurement specialists typically have cybersecurity roles, and these roles may be performed by third parties.

Training might include attendance at conferences that provide deep dive sessions, vendor-specific training on tools used, and certificate programs. Payment for external training and certificate programs might be done only on a reimbursement basis after successful completion."""
},
        'WORKFORCE-4b':{
    "titulo": "Cybersecurity knowledge, skill, and ability requirements and gaps are identified for both current and future operational needs, at least in an ad hoc manner",
    "aclaracion": """To identify gaps, you first might create a skills inventory to identify and document the current skill set of the organization’s personnel. This inventory provides a snapshot of current capabilities and can be used to diagnose resource shortages and gaps against both your current and future workforce needs.

The skills inventory is compared to the identified cybersecurity responsibilities for the function (WORKFORCE-3a) to identify skills that the organization does not possess. The resulting skill gap provides insight into the current and future skill needs of the organization. These skill gaps may prevent the organization from performing adequately in managing cyber risks and may result in additional risk."""
},
        'WORKFORCE-4c':{
    "titulo": "Identified cybersecurity knowledge, skill, and ability gaps are addressed through training, recruiting, and retention efforts",
    "aclaracion": """An organization can address knowledge, skill, and ability gaps identified in WORKFORCE-4b in a number of ways: existing staff may be trained to acquire new skills, new staff may be hired to acquire the necessary skills, or the skills may be acquired by outsourcing the work that requires them. As gaps are closed, the skills inventory should be updated to ensure that recruiting and training efforts are aligned with current needs."""
},
        'WORKFORCE-4d':{
    "titulo": "Cybersecurity training is provided as a prerequisite to granting access to assets that are important to the delivery of the function",
    "aclaracion": """New personnel and personnel transferred into new positions are trained in cybersecurity principles, requirements, and best practices before they are allowed access to IT, OT, and information assets. The training may include cybersecurity training specific to the responsibilities of the position or specific to the assets that will be accessed in the position (such as supply chain security or cloud security training), as well as general cybersecurity training that applies to all personnel."""
},
        'WORKFORCE-4e':{
    "titulo": "The effectiveness of training programs is evaluated periodically, and improvements are made as appropriate",
    "aclaracion": """A process should exist to determine the effectiveness of training for meeting the training needs of staff involved in the cybersecurity program.

These are examples of methods used to assess training effectiveness:
• testing in the training context
• post-training surveys of training participants
• post-training surveys of training participants' managers about their satisfaction with the impact of the training on participants’ ability to perform their cybersecurity responsibilities
• assessment mechanisms embedded in training materials

Document suggested improvements to the training plan based on the evaluation of the effectiveness of training activities and implement improvements when feasible."""
},
        'WORKFORCE-4f':{
    "titulo": "Training programs include continuing education and professional development opportunities for personnel with significant cybersecurity responsibilities",
    "aclaracion": """The broad range of skills necessary to adequately perform the competencies required in the cybersecurity program requires extensive and ongoing training. Due to the critical nature of these program responsibilities, it is important that opportunities for cybersecurity personnel to get training are planned for and budgeted for."""
},
        'WORKFORCE-5a':{
    "titulo": "Documented procedures are established, followed, and maintained for activities in the WORKFORCE domain",
    "aclaracion": """The activities in the WORKFORCE domain are formally documented in some way (such as standard operating procedures, process flow diagrams, RACI charts, and swim lane diagrams). The activities are intentionally designed or described to serve the organization rather than being ad hoc. Documenting procedures helps ensure that they are repeatable and produce expected outcomes. The level of detail included in documentation should be a sufficient to enable consistent performance of domain activities by different people and new employees assuming relevant domain experience and sufficient on-board training.

Also, procedure documentation is made available to and is used by relevant personnel. The documentation is updated as needed to reflect changes in the organizational or operational environment. Additionally, organizations may consider including exceptions processes in documented procedures to ensure that the organization reacts appropriately to unexpected events or situations."""
},
        'WORKFORCE-5b':{
    "titulo": "Adequate resources (people, funding, and tools) are provided to support activities in the WORKFORCE domain",
    "aclaracion": """When determining the adequacy of resources, it may help to consider whether there are any WORKFORCE domain activities not currently being performed that the organization would perform if it had additional people, funding, or tools. An additional consideration may be whether the organization has implemented all practices it has targeted for implementation and whether additional resources are necessary to address potential gaps.

Adequate resources are provided in the form of people, funding, and tools to ensure that WORKFORCE domain practices can be performed as intended. The performance of this practice can be evaluated by determining whether any desired practices have not been implemented due to a shortage of resources.

These are examples of people involved in WORKFORCE domain activities:
• cybersecurity, business continuity, and IT operations officers, directors, and managers
• staff responsible for training and skill development
• staff responsible for designing and performing cybersecurity awareness activities

These are examples of tools that might be used in WORKFORCE domain activities:
• a performance management system that supports establishing performance goals and objectives and evaluating performance against them
• job description templates that reflect standard resilience obligations, roles, and responsibilities, required skills, and specific job requirements (e.g., certifications)
• methods for delivering awareness and training materials, such as user on-demand training
• tools for tracking awareness and training course attendance

Adequacy of resources should be determined on an ongoing basis through regular reviews of the domain program and reviews of domain resources in budgeting activities. It is a common point of concern that there is not enough time to complete cybersecurity program activities. This is addressed primarily through increasing staff and secondarily through increasing funding and tools.

When determining the adequacy of staff, also consider whether the cybersecurity program has sufficient capacity so that the individuals that make up the program can regularly attend training, implement and maintain tools, and respond to incidents while conducting day-to-day operations and meeting the cybersecurity objectives of the organization."""
},
        'WORKFORCE-5c':{
    "titulo": "Up-to-date policies or other organizational directives define requirements for activities in the WORKFORCE domain",
    "aclaracion": """Activities in the WORKFORCE domain receive documented guidance and direction from the organization in the form of policies or similar directives. Strategic business objectives drive the development of documented policies or other organizational directives to ensure activities support the accomplishment of the organization’s mission.

Policies or other organizational directives for WORKFORCE domain activities may contain:
• responsibility, authority, and ownership for performing WORKFORCE activities
• procedures, standards, and guidelines for WORKFORCE activities such as training, vetting, and awareness
• descriptions of the function's cybersecurity responsibilities
• list of the triggers that initiate review and update of cybersecurity responsibilities and job requirements
• training and awareness attendance requirements
• requirements for the frequency of evaluating the effectiveness of cybersecurity awareness activities
• methods for measuring adherence to policy, exceptions granted, and policy violations
• procedures for the granting and management of exceptions"""
},
        'WORKFORCE-5d':{
    "titulo": "Responsibility, accountability, and authority for the performance of activities in the WORKFORCE domain are assigned to personnel",
    "aclaracion": """The intent of this practice is that specific people (or people in specific roles) are held accountable for ensuring the achievement of expected results of WORKFORCE domain activities and that they are given the appropriate authority to act and to perform their assigned responsibilities.

These are examples of how to formalize responsibility and authority for WORKFORCE domain activities:
• defining roles and responsibilities in policies (see WORKFORCE-5c)
• developing position descriptions and conducting associated performance management activities
• including process tasks and responsibility for these tasks in position descriptions
• developing and implementing contractual instruments (including service level agreements) with external entities to establish responsibility and authority for performing WORKFORCE domain tasks on outsourced functions
• including WORKFORCE domain tasks in measuring performance of external entities against contractual instruments

Additionally, consider how the knowledge developed by personnel within this domain should be managed and shared. This includes determining what processes and tools should be used for knowledge sharing and identifying who will be responsible for making the best use of internal knowledge."""
},
        'WORKFORCE-5e':{
    "titulo": "Personnel performing activities in the WORKFORCE domain have the skills and knowledge needed to perform their assigned responsibilities",
    "aclaracion": """The intent of this practice is that specific people (or people in specific roles) are held accountable for ensuring the achievement of expected results of WORKFORCE domain activities and that they are given the appropriate authority to act and to perform their assigned responsibilities.

These are examples of how to formalize responsibility and authority for WORKFORCE domain activities:
• defining roles and responsibilities in policies (see WORKFORCE-5c)
• developing position descriptions and conducting associated performance management activities
• including process tasks and responsibility for these tasks in position descriptions
• developing and implementing contractual instruments (including service level agreements) with external entities to establish responsibility and authority for performing WORKFORCE domain tasks on outsourced functions

including WORKFORCE domain tasks in measuring performance of external entities against contractual instruments"""
},
        'WORKFORCE-5f':{
    "titulo": "The effectiveness of activities in the WORKFORCE domain is evaluated and tracked",
    "aclaracion": """The organization should measure the performance of WORKFORCE activities to ensure they are being performed as described in plans, policies, and procedures for the WORKFORCE domain. Appropriate metrics should be developed and collected to detect deviations in performance and measure the extent to which WORKFORCE domain activities are achieving their intended purpose."""
},})

raw_descripcion_c2m2.update({
        'ARCHITECTURE-1a':{
    "titulo": "The organization has a strategy for cybersecurity architecture, which may be developed and managed in an ad hoc manner",
    "aclaracion": """There is a desired outcome for the cybersecurity architecture strategy and general agreement on how to achieve it. For example, the X architecture strategy may be focused on preventing unauthorized access, and there is consensus on the design decisions concerning proposed authentication and authorization solutions."""
},
        'ARCHITECTURE-1b':{
    "titulo": "A strategy for cybersecurity architecture is established and maintained in alignment with the organization’s cybersecurity program strategy (PROGRAM-1b) and enterprise architecture",
    "aclaracion": """The cybersecurity architecture strategy is kept current and relevant. A cybersecurity architecture strategy for protecting legacy mainframe systems, for example, will likely be out of step with a cybersecurity program goal of accommodating secure mobile devices and an enterprise architecture goal of moving to the cloud and providing data as an enterprise-wide asset."""
},
        'ARCHITECTURE-1c':{
    "titulo": "A documented cybersecurity architecture is established and maintained that includes IT and OT systems and networks and aligns with system and asset categorization and prioritization",
    "aclaracion": """The cybersecurity architecture is documented so that it can be communicated to and reviewed by important stakeholders. The cybersecurity architecture supports reasoning about asset prioritization and important architectural safeguards concerning the interactions among IT and OT assets. For example, design decisions concerning trust boundaries need to be documented in terms of the architectural elements involved and the information exchanges among them. The cybersecurity architecture should include appropriate considerations for assets used in the delivery of the function or that may increase cyber risk to the function, including mobile assets, personal computing and networking equipment used for remote connectivity, field devices, VoIP, badging and other physical access systems, and digital signage."""
},
        'ARCHITECTURE-1d':{
    "titulo": "Governance for cybersecurity architecture (such as an architecture review process) is established and maintained that includes provisions for periodic architectural reviews and an exceptions process",
    "aclaracion": """There is sufficient oversight of the cybersecurity architecture or equivalent cybersecurity architecture governance function to prevent architectural drift—the discrepancy between the documented architecture and the implemented architecture. For example, proposed changes to the architecture are subject to review and approval, and exceptions are approved with knowledge of the risks and consequences."""
},
        'ARCHITECTURE-1e':{
    "titulo": "Senior management sponsorship for the cybersecurity architecture program is visible and active",
    "aclaracion": """Visible and active sponsorship by senior management might include regular communications by senior management about the importance and value of the cybersecurity architecture, organizational support for establishing and implementing governance for cybersecurity architecture (such as an architecture review process), and funding awards and recognition programs for staff who make significant contributions toward achieving cybersecurity objectives."""
},
        'ARCHITECTURE-1f':{
    "titulo": "The cybersecurity architecture establishes and maintains cybersecurity requirements for the organization’s assets",
    "aclaracion": """Select and document requirements for the appropriate level of confidentiality, integrity, and availability of IT, OT, and information assets. A common expression of these requirements are organizational policies associated with the selection and implement of controls for the organization’s assets."""
},
        'ARCHITECTURE-1g':{
    "titulo": "Cybersecurity controls are selected and implemented to meet cybersecurity requirements",
    "aclaracion": """The cybersecurity architecture includes design decisions—tactics—to implement cybersecurity requirements defined in ARCHITECTURE-1f. For example, confidentiality—the requirement not to disclose sensitive information to unauthorized parties—may be realized by a control that ensures no credit card information is retained by a web-based user interface after a payment transaction has completed. As another example, confidentiality and integrity may be addressed by placing additional encryption controls on external connections such as cellular, satellite, or city fiber provided by an external entity. Selected controls are documented in the cybersecurity architecture."""
},
        'ARCHITECTURE-1h':{
    "titulo": "The cybersecurity architecture strategy and program are aligned with the organization’s enterprise architecture strategy and program",
    "aclaracion": """Alignment of these strategies avoids mismatched expectations between business and technical stakeholders. For example, the enterprise goals of protecting intellectual property and sensitive business data are supported by the cybersecurity goals of minimizing attack surfaces and establishing secure defaults."""
},
        'ARCHITECTURE-1i':{
    "titulo": "Conformance of the organization’s systems and networks to the cybersecurity architecture is evaluated periodically and according to defined triggers, such as system changes and external events",
    "aclaracion": """The cybersecurity architecture is treated as a resource that helps maintain an organization’s security posture. Periodic evaluations of conformance to the cybersecurity architecture are a risk-reduction technique. For example, a proposed repurposing or virtualization of a server is a design decision that should be assessed for its effect on the architecture. Evaluations should include devices that may increase cyber risk to the function, such as mobile assets, personal computing and networking equipment used for remote connectivity, field devices, VoIP, badging and other physical access systems, and digital signage. Advanced cybersecurity techniques such as threat hunting and active defense may aid in identifying non-conforming systems or networks."""
},
        'ARCHITECTURE-1j':{
    "titulo": "The cybersecurity architecture is guided by the organization’s risk analysis information (RISK-3d) and threat profile (THREAT-2e)",
    "aclaracion": """Risk analysis output such as prioritized risk categories, and threat profile information such as targets in certain types of attacks, are potential sources of information on the likely architectural tactics needed to detect, resist, react to, and recover from attacks. To align the cybersecurity architecture with the threat profile, organizations may review the targeted assets, objectives, and attack methods that may be employed by threat actors and adjust the cybersecurity architecture accordingly. For example, maintaining an audit trail is a tactic to support accountability and recovery from attacks, and providing redundant servers is a tactic to support availability and business continuity."""
},
        'ARCHITECTURE-1k':{
    "titulo": "The cybersecurity architecture addresses predefined states of operation (SITUATION-3g)",
    "aclaracion": """The design of the cybersecurity architecture should account for necessary requirements to support predefined states of operation that may need to be engaged by the organization. For example, monitoring requirements may need to be built into the architecture to help support decisions to shut down assets if there are indicators of a potential outage. As another example, if a safety-related incident occurs and a temporary elevation of privileges is required, the system could automatically increase the verbosity of logging."""
},
        'ARCHITECTURE-2a':{
    "titulo": "Network protections are implemented, at least in an ad hoc manner",
    "aclaracion": """Protections are implemented that meet the desired outcomes in the cybersecurity architecture strategy. In the context of the ARCHITECTURE domain, the implementation of these protections are based upon standardized requirements that are documented in a cybersecurity architecture. Since this practice may be performed in an ad hoc manner, they may in general align with these requirements, but may not be implemented according to a documented process or procedure."""
},
        'ARCHITECTURE-2b':{
    "titulo": "The organization’s IT systems are separated from OT systems through segmentation, either through physical means or logical means, at least in an ad hoc manner",
    "aclaracion": """This is a minimal approach, ranging from firewalls to remote access servers (a.k.a. jump boxes). Segmentation is an architectural tactic that provides a first line of defense aimed at containing the spread of attacks and preventing traversal of bad actors across systems (e.g., Web-facing systems, IT systems, and OT systems). Segmentation may include separation, implementation of trust zones, implementation of demilitarized zones (DMZs), or other architectural tactics."""
},
        'ARCHITECTURE-2c':{
    "titulo": "Network protections are defined and enforced for selected asset types according to risk and priority (for example, internal assets, perimeter assets, assets connected to the organization’s Wi-Fi, cloud assets, remote access, and externally owned devices)",
    "aclaracion": """Network protections should be designed to enforce defined controls based on different asset types. The decision to implement stricter controls may be based on factors like the trust of certain asset types or the sensitivity of information that may be accessed by an asset type. For example, remote connections could present greater risk and would be subject to additional protections. Alternatively, IT assets that only operate on the internal network may be more trusted and therefore require less rigorous network protections."""
},
        'ARCHITECTURE-2d':{
    "titulo": "Assets that are important to the delivery of the function are logically or physically segmented into distinct security zones based on asset cybersecurity requirements",
    "aclaracion": """This practice expands on ARCHITECTURE-2b to include assets important to delivery of the function. The practice goes on to note that the segmentation should be based on defined cybersecurity requirements. Criteria for creation of different security zones may be based on several factors. These are some examples of factors:
- specific safety, reliability, and security requirements
- importance of the asset to the function
- the tasks performed by the asset
- whether the asset is managed by a third party
- who has access to the asset
- whether remote access to the asset is enabled
- the degree of trust associated with the asset
- applying cybersecurity controls to groups of assets
- limiting the impacts of potential cyber intrusions

Additionally, these criteria should be clearly documented in the cybersecurity architecture or in a similar document. This helps those not privy to the original decision-making process understand why each criterion is needed. For example, OT assets that have unique characteristics (e.g., those that depend on insecure legacy software or have high availability requirements) may require a specific cybersecurity architecture design to achieve the operational goals of the organization. Additionally, organizations should consider standards and guidelines when planning for segmentation."""
},
        'ARCHITECTURE-2e':{
    "titulo": "Network protections incorporate the principles of least privilege and least functionality",
    "aclaracion": """Network segments should be designed to separate activities that present a greater risk to the organization. For example, the administration of network infrastructure should be done on a separate management network that is restricted to only specific administrative accounts and uses stronger authentication techniques like multifactor authentication. Similarly, the organization may restrict management of OT devices to specific workstations on the same logical network."""
},
        'ARCHITECTURE-2f':{
    "titulo": "Network protections include monitoring, analysis, and control of network traffic for selected security zones (for example, firewalls, allowlisting, intrusion detection and prevention systems [IDPS])",
    "aclaracion": """Network protections include capabilities to monitor, analyze, and control network traffic. Different security zones may require increased levels of network protections based on cybersecurity requirements. For example, if the organization has a network segment for devices that connect via a guest Wi-Fi access point, network traffic may not be heavily monitored but there would be increased control to ensure it does not cross over to the internal network. As another example, a management network may be heavily monitored, actions performed on the network may be subject to increased analysis, and access may be strictly controlled."""
},
        'ARCHITECTURE-2g':{
    "titulo": "Web traffic and email are monitored, analyzed, and controlled (for example, malicious link blocking, suspicious download blocking, email authentication techniques, IP address blocking)",
    "aclaracion": """Network protections should include capabilities to monitor, analyze, and control web traffic and email. The web and email are common vectors that attackers use to attempt to gain credentials or other sensitive information from users. Phishing and watering hole attacks are commonly used to distribute malware or obtain user credentials that are leveraged in the early stages of the kill chain. The organization may consider protections such as monitoring links and attachments in emails, quarantining suspicious downloads, and using DNS filtering to reduce the chance of attackers using these attack vectors to gain a foothold on the network."""
},
        'ARCHITECTURE-2h':{
    "titulo": "All assets are segmented into distinct security zones based on cybersecurity requirements",
    "aclaracion": """This practice expands on ARCHITECTURE-2d to include all assets. The practice goes on to note that the segmentation should be based on defined cybersecurity requirements. Criteria for creation of different security zones may be based on several factors. These are some examples of factors:

• specific safety, reliability, and security requirements
• importance of the asset to the function
• the tasks performed by the asset
• whether the asset is managed by a third party
• who has access to the asset
• whether remote access to the asset is enabled
• the degree of trust associated with the asset
• applying cybersecurity controls to groups of assets
• limiting the impacts of potential cyber intrusions
• the characteristics of the network (e.g., guest wireless network)

Additionally, these criteria should be clearly documented in the cybersecurity architecture or in a similar document. This helps those not privy to the original decision-making process understand why each criterion is needed. For example, OT assets that have unique characteristics (e.g., those that depend on insecure legacy software or have high availability requirements) may require a specific cybersecurity architecture design to achieve the operational goals of the organization. Additionally, organizations should consider standards and guidelines when planning for segmentation. It is important to note, there are several ways to implement this practice including application of a zero trust model."""
},
        'ARCHITECTURE-2i':{
    "titulo": "Separate networks are implemented, where warranted, that logically or physically segment assets into security zones with independent authentication",
    "aclaracion": """The cybersecurity requirements of certain assets may require isolation through logical or physical segmentation from other organizational networks. In addition, these networks should include an independent authentication scheme that is not shared with other organizational systems. An organization may utilize this type of segmentation for critical OT assets."""
},
        'ARCHITECTURE-2j':{
    "titulo": "OT systems are operationally independent from IT systems so that OT operations can be sustained during an outage of IT systems",
    "aclaracion": """OT systems should be architected in such a way that they are able to continue operations when there is an outage or disruption to IT systems. The organization should not only implement manual backup processes, but these processes should be tested to ensure that they function as expected.

OT systems refer to assets that operate on the OT network segment. These assets might resemble traditional IT assets, except that they support OT operations. When considering this practice, be aware that OT systems are sometimes dependent on IT systems that operate on a separate IT network segment. The intent in this practice is to ensure that service delivery or production activities supported by OT systems can be sustained if IT systems are unavailable for any reason."""
},
        'ARCHITECTURE-2k':{
    "titulo": "Device connections to the network are controlled to ensure that only authorized devices can connect (for example, network access control [NAC])",
    "aclaracion": """Network connections should be controlled by the organization at the device level. This may be achieved through a solution like network access control that does not allow devices that do not meet specific security requirements to connect to the network."""
},
        'ARCHITECTURE-2l':{
    "titulo": "The cybersecurity architecture enables the isolation of compromised assets",
    "aclaracion": """This practice expands on the implementation of architectural tactics such as network segmentation (ARCHITECTURE-2a) and restricting network to authorized devices (ARCHITECTURE-2k). The cybersecurity architecture may include monitoring that enables the organization to detect if an asset is compromised and isolate it on a logically separate network. This could enable incident responders to perform analysis on the system in a safe environment, while not impacting other production networks."""
},})

raw_descripcion_c2m2.update({
        'ARCHITECTURE-3a':{
    "titulo": "Logical and physical access controls are implemented to protect assets that are important to the delivery of the function, where feasible, at least in an ad hoc manner",
    "aclaracion": """Cybersecurity controls are implemented to manage the risks associated with unauthorized and/or inappropriate levels of access to IT, OT, and information assets, including physical assets. Logical controls may be administrative (e.g., policies, procedures), operational (e.g., system maintenance, capacity management), and technical (e.g., authentication schemes, system logging). Physical controls may also be administrative (e.g., policies, procedures), operational (e.g., fences, locks, signage), and technical (e.g., electronic badge readers, motion detectors, entry point logging)."""
},
        'ARCHITECTURE-3b':{
    "titulo": "Endpoint protections (such as secure configuration, security applications, and host monitoring) are implemented to protect assets that are important to the delivery of the function, where feasible, at least in an ad hoc manner",
    "aclaracion": """Endpoint protections refer to cybersecurity controls applied directly to IT and OT assets. These controls should be focused on prevention of endpoint security risks such as exploits, attacks and inadvertent data leakage caused by human error. Endpoint protections may include configuration hardening, configuration policies and rules, endpoint detection and response software, anti-malware software, monitoring software agents, data loss prevention tools, host-based intrusion detection and firewalls, and other protections."""
},
        'ARCHITECTURE-3c':{
    "titulo": "The principle of least privilege (for example, limiting administrative access for users and service accounts) is enforced",
    "aclaracion": """Accounts should be created and configured consistent with the principle of least privilege. The principle of least privilege is a security requirement that establishes limitations on authorized users only to the privileges they require to perform assigned tasks in accordance with their job responsibilities and roles and nothing more. The principle of least privilege also applies to information system processes, ensuring that the processes operate at privilege levels no higher than necessary to accomplish required organizational missions and/or functions.

In the context of this practice, it is imperative that organizations also apply the principle of least privilege when designing, developing, and implementing IT and OT systems, and ensuring that the mechanisms and controls used to implement the principle of least privilege are feasible and operate as designed. The design and construction of Zero Trust architectures, for example, must establish the principle of least privilege as a key requirement to meet the key objectives of this authentication approach."""
},
        'ARCHITECTURE-3d':{
    "titulo": "The principle of least functionality (for example, limiting services, limiting applications, limiting ports, limiting connected devices) is enforced",
    "aclaracion": """Assets should be configured to provide only essential capabilities and to restrict unnecessary functionality. For example, if a system is configured to operate as an email server, ports not associated with this service should be closed and applications/services should be disabled if they do not support the sending and receiving of email."""
},
        'ARCHITECTURE-3e':{
    "titulo": "Secure configurations are established and maintained as part of the asset deployment process where feasible",
    "aclaracion": """Secure configuration of assets should be considered prior to deployment in a production environment where feasible. The organization should consider measures such as applying patches, enabling host-based protections, configuring logging to support higher-level analysis, and disabling unnecessary default accounts prior to deploying an asset."""
},
        'ARCHITECTURE-3f':{
    "titulo": "Security applications are required as an element of device configuration where feasible (for example, endpoint detection and response, host-based firewalls)",
    "aclaracion": """Security applications should be an element of device configuration where feasible. The organization should consider protections such as endpoint detection and response solutions that monitor and respond to malicious activity and provide logs to a higher level analysis platform. Host-based firewalls are another consideration for device configuration as they can be configured to allow only essential communication."""
},
        'ARCHITECTURE-3g':{
    "titulo": "The use of removeable media is controlled (for example, limiting the use of USB devices, managing external hard drives)",
    "aclaracion": """Removeable media should be controlled and restricted as necessary to reduce risk. The organization may consider technical controls to restrict the use of removeable devices on systems where there is not a business purpose, operational controls that restrict use of removeable media by policy, or a combination of both."""
},
        'ARCHITECTURE-3h':{
    "titulo": "Cybersecurity controls are implemented for all assets within the function either at the asset level or as compensating controls where asset-level controls are not feasible",
    "aclaracion": """This practice extends the architectural tactics for cybersecurity controls beyond assets that are important to the delivery of the function to include all assets used for the delivery of the function. The practice also requires that cybersecurity controls be implemented at the asset level where feasible. Compensating controls should be implemented in situations where an asset does not support cybersecurity controls at the asset level to sufficiently reduce risk. For example, if an asset does not support encrypted communications, no direct connections should be permitted with the device and all communications should be routed through an intermediary device."""
},
        'ARCHITECTURE-3i':{
    "titulo": "Maintenance and capacity management activities are performed for all assets within the function",
    "aclaracion": """Maintenance and capacity management support operational goals by helping to ensure the availability of assets important to the delivery of the function. Organizations should plan for adequate maintenance to be performed with as little impact on operations as possible. This may include performance of preventative maintenance to avoid unanticipated equipment failure, as well as the scheduling of maintenance for planned outage windows or other off-peak operational hours. Capacity management planning requires an understanding of future operational needs of the organization and adequate budget, equipment, and tools to meet those needs. This may require advanced planning and engagement with budgeting processes and organizational leadership to develop and communicate appropriate justification for necessary resources."""
},
        'ARCHITECTURE-3j':{
    "titulo": "The physical operating environment is controlled to protect the operation of assets within the function",
    "aclaracion": """Protection of the operating environment is important for continued operation of assets used for the delivery of the function. Physical and environmental protections should be implemented that support the sustainability of the operating environment. Consideration of these requirements will help prevent instability of the function or other cascading impacts."""
},
        'ARCHITECTURE-3k':{
    "titulo": "More rigorous cybersecurity controls are implemented for higher priority assets",
    "aclaracion": """Assets designated as higher priority through the prioritization process in ASSET-1c likely pose a greater risk to the function or process sensitive data and should be subject to more rigorous cybersecurity controls. ARCHITECTURE-1c notes that a cybersecurity architecture would be in alignment with additional security objectives for higher priority assets. Examples of more rigorous cybersecurity controls include enhanced monitoring of access, additional authentication factors, or a change management process with additional testing and approvals."""
},
        'ARCHITECTURE-3l':{
    "titulo": "Configuration of and changes to firmware are controlled throughout the asset lifecycle",
    "aclaracion": """Through the lifecycle of an asset, it may be necessary to change or update the firmware for reasons such as enabling specific functionality or improving performance. Where possible, the organization should carefully test changes to firmware prior to deployment, because these changes could also cause unanticipated behavior of the asset or other connected assets."""
},
        'ARCHITECTURE-3m':{
    "titulo": "Controls (such as allowlists, blocklists, and configuration settings) are implemented to prevent the execution of unauthorized code",
    "aclaracion": """In addition to the secure configuration measures in ARCHITECTURE-3e, the organization should implement controls to prevent the execution of unauthorized software and code. The organization may use a blocklist policy to explicitly define applications that are not permitted or use an allowlist policy that specifies a limited set of applications that are permitted. Additionally, the organization may choose to block the execution of code such as JavaScript or macro code on assets."""
},
        'ARCHITECTURE-4a':{
    "titulo": "Software developed in-house for deployment on higher priority assets is developed using secure software development practices",
    "aclaracion": """Secure software development practices are codified in several frameworks such as, the NIST Secure Software Development Framework (SSDF), Building Security In Maturity Model (BSIMM), or the Open Web Application Security Project (OWASP). Selection of secure development practices from established frameworks should include consideration of the organization's operational needs, risk appetite, and the threat environment. Security should be a consideration in each phase of the software development lifecycle, including requirements definition, design, development, testing, and maintenance.

Organizations should also consider the risks inherent in the use of less formal software development processes, such as no-code development platforms. For example, open-source content management systems typically have templates and other plugins that are created by third parties and could introduce risk to the organization."""
},
        'ARCHITECTURE-4b':{
    "titulo": "The selection of procured software for deployment on higher priority assets includes consideration of the vendor’s secure software development practices",
    "aclaracion": """The organization may enforce secure software development practices with vendors through various means such as contractual requirements and technical testing of vendor code. The organization may specify secure design and coding practices from vendors such as those identified in established standards including the NIST Secure Software Development Framework (SSDF), Building Security In Maturity Model (BSIMM), and Open Web Application Security Project (OWASP). This can be done by observing the behavior of the application and inferring the vendor’s coding practices, or by running some tests to uncover insecure practices such as buffer overflow, SQL injection, and poor authentication. Beyond that, the cybersecurity architecture can facilitate the integration and interoperability of procured system components (for example, by providing secure interfaces to third-party software).

Additional consideration should be given to high priority suppliers (THIRD-PARTIES-1c) because they supply, maintain, or operate critical software components that are essential to the operation of the function. The definition of a critical software component may vary widely depending on industry or critical infrastructure sector, and may be informed by commonly-used frameworks or control sets. For example NIST provides a definition of critical software under Executive Order 14028 that some organizations may be required to adopt.

This activity is related to the cybersecurity architecture activities associated with selecting vendors based on their secure software development practices (THIRD-PARTIES-2h and ARCHITECTURE-4e)."""
},
        'ARCHITECTURE-4c':{
    "titulo": "Secure software configurations are required as part of the software deployment process for both procured software and software developed in-house",
    "aclaracion": """Prior to deployment of software on an asset, configuration settings should be reviewed to ensure that they align with cybersecurity requirements for the asset. Misconfiguration of software could introduce vulnerabilities that could be leveraged by an attacker."""
},
        'ARCHITECTURE-4d':{
    "titulo": "All software developed in-house is developed using secure software development practices",
    "aclaracion": """This practice extends the architectural tactics for secure software development practices noted at MIL1. This practice requires that secure software development practices are used for all software that is developed in-house."""
},
        'ARCHITECTURE-4e':{
    "titulo": "The selection of all procured software includes consideration of the vendor’s secure software development practices",
    "aclaracion": """This practice extends the architectural tactics for selection of procured software noted at MIL1. This practice requires that the organization consider the software development practices of vendors for all procured software. The organization may specify secure design and coding practices from vendors such as those identified in established standards including the NIST Secure Software Development Framework (SSDF), Building Security In Maturity Model (BSIMM), and Open Web Application Security Project (OWASP).

Additional consideration should be given to high priority suppliers (THIRD-PARTIES-1c) because they supply, maintain, or operate critical software components that are essential to the operation of the function. The definition of a critical software component may vary widely depending on industry or critical infrastructure sector and may be informed by commonly used frameworks or control sets. For example, NIST provides a definition of critical software under Executive Order 14028 that some organizations may be required to adopt.

This activity is related to the cybersecurity architecture activities associated with selecting vendors based on their secure software development practices (THIRD-PARTIES-2h and ARCHITECTURE-4b)."""
},
        'ARCHITECTURE-4f':{
    "titulo": "The architecture review process evaluates the security of new and revised applications prior to deployment",
    "aclaracion": """New and revised applications may introduce changes to the interfaces, behavior, and interactions of cybersecurity architectural elements. Such changes are subject to review and approval by an architecture review board or similar authoritative organizational entity."""
},
        'ARCHITECTURE-4g':{
    "titulo": "The authenticity of all software and firmware is validated prior to deployment",
    "aclaracion": """The authenticity of software, particularly software downloaded from the internet, should be verified prior to execution within organizational systems. The authenticity of software can be verified by ensuring that it is digitally signed or by comparing a hash of the software to one published by the vendor. Firmware should also be verified for authenticity through similar steps like comparing a hash of the binary to one provided by the vendor."""
},
        'ARCHITECTURE-4h':{
    "titulo": "Security testing (for example, static testing, dynamic testing, fuzz testing, penetration testing) is performed for in-house-developed and in-house-tailored applications periodically and according to defined triggers, such as system changes and external events",
    "aclaracion": """Software security testing provides validation and verification that the software performs as expected under normal operating conditions and does not contain control weaknesses or vulnerabilities that could pose additional risk to the organization.

Security testing should be a consideration in each phase of the software development lifecycle, including requirements definition, design, development, testing, and maintenance."""
},})

raw_descripcion_c2m2.update({
        'ARCHITECTURE-5a':{
    "titulo": "Sensitive data is protected at rest, at least in an ad hoc manner",
    "aclaracion": """Authentication techniques (e.g., credential management, digital certificates, biometric identification, multifactor authentication), authorization techniques (e.g., access control mechanisms), and protection techniques (e.g., encryption and data masking) are typical architectural tactics for protecting sensitive data at rest. Applying multiple techniques is not required for implementation of this practice. Data at rest may include data stored within dormant virtualized assets."""
},
        'ARCHITECTURE-5b':{
    "titulo": "All data at rest is protected for selected data categories",
    "aclaracion": """Information can be categorized (as referenced in ASSET-2c) according to several security considerations including sensitivity, value, criticality, or legal requirements. This practice extends the architectural tactics for data at rest noted in ARCHITECTURE-5a, such as authentication (e.g., credential management, digital certificates, biometric identification, multifactor authentication), authorization (e.g., access control mechanisms), and protection (e.g., encryption and data masking). Architectural data protection tactics may also include, for example, the use of a secure data access layer instead of permitting direct access to data stores."""
},
        'ARCHITECTURE-5c':{
    "titulo": "All data in transit is protected for selected data categories",
    "aclaracion": """Cryptographic protocols and data masking are examples of typical architectural tactics for protecting sensitive data in transit and promoting secure data sharing. Depending on the data category, additional protections such as the use of a virtual private network may be necessary."""
},
        'ARCHITECTURE-5d':{
    "titulo": "Cryptographic controls are implemented for data at rest and data in transit for selected data categories",
    "aclaracion": """This practice builds on ARCHITECTURE-5a, ARCHITECTURE-5b, and ARCHITECTURE-5c by introducing cryptographic controls. The cybersecurity architecture supports the establishment and maintenance of cryptographic controls for protection of data at rest or in transit. This includes the selection, retirement, and replacement of cryptographic controls to keep pace with changes in technology (such as quantum computing). It embodies design decisions and rationales about the desired level of encryption. For example, some cryptographic algorithms perform better than others, and so there are tradeoffs concerning strength of encryption versus system performance and ease of maintenance. There are also design considerations for data at rest, such as full disk encryption, file-based encryption, and container-based encryption. Data at rest may include data stored within dormant virtualized assets. The term “selected data categories” is used in this practice to signify that organizations should explicitly select the types of data that are required to be encrypted during transit. For example, the organization may elect not to encrypt OT signals on an isolated network but may require encryption for all data in transit in a web-facing application."""
},
        'ARCHITECTURE-5e':{
    "titulo": "Key management infrastructure (that is, key generation, key storage, key destruction, key update, and key revocation) is implemented to support cryptographic controls",
    "aclaracion": """Examples of architectural tactics for management of public/private key pairs and certificates include operating system and browser-supported key stores, remote key servers, and cryptographic tokens and smart cards. Maintenance of key management infrastructure includes consideration of changes in technology that may impact security (such as quantum computing)."""
},
        'ARCHITECTURE-5f':{
    "titulo": "Controls to restrict the exfiltration of data (for example, data loss prevention tools) are implemented",
    "aclaracion": """Examples of controls to restrict the exfiltration of data include architectural tactics such as authentication and authorization, restricting remote access (including restricting use of cloud services), and monitoring user activity (e.g., for high-volume uploads of data to external systems)."""
},
        'ARCHITECTURE-5g':{
    "titulo": "The cybersecurity architecture includes protections (such as full disk encryption) for data that is stored on assets that may be lost or stolen",
    "aclaracion": """Examples of controls to protect data in the event of physical asset loss include encryption (e.g. full disk encryption) or applications that would allow the organization to initiate a remote erasure of the data on the device. Implementation of these controls should be based on the categories of data that are stored on a device."""
},
        'ARCHITECTURE-5h':{
    "titulo": "The cybersecurity architecture includes protections against unauthorized changes to software, firmware, and data",
    "aclaracion": "For example, the cybersecurity architecture enforces the use of cryptographic controls such as digital certificates and rejects software or firmware updates that have not been cryptographically signed."
},
        'ARCHITECTURE-6a':{
    "titulo": "Documented procedures are established, followed, and maintained for activities in the ARCHITECTURE domain",
    "aclaracion": "The activities in the ARCHITECTURE domain are formally documented in some way (such as standard operating procedures, process flow diagrams, RACI charts, and swim lane diagrams). The activities are intentionally designed or described to serve the organization rather than being ad hoc. Documenting procedures helps ensure that they are repeatable and produce expected outcomes. The level of detail included in documentation should be a sufficient to enable consistent performance of domain activities by different people and new employees assuming relevant domain experience and sufficient on-board training.\n\nAlso, procedures documentation is made available to and is used by relevant personnel. The documentation is updated as needed to reflect changes in the organizational or operational environment. Additionally, organizations may consider including exceptions processes in documented procedures to ensure that the organization reacts appropriately to unexpected events or situations."
},
        'ARCHITECTURE-6b':{
    "titulo": "Adequate resources (people, funding, and tools) are provided to support activities in the ARCHITECTURE domain",
    "aclaracion": "When determining the adequacy of resources, it may help to consider whether there are any ARCHITECTURE domain activities not currently being performed that the organization would perform if it had additional people, funding, or tools. An additional consideration may be whether the organization has implemented all practices it has targeted for implementation and whether additional resources are necessary to address potential gaps.\n\nAdequate resources are provided in the form of people, funding, and tools to ensure that ARCHITECTURE domain practices can be performed as intended. The performance of this practice can be evaluated by determining whether any desired practices have not been implemented due to a shortage of resources.\n\nThese are examples of people involved in ARCHITECTURE domain activities:\n• staff responsible for developing cybersecurity architecture strategy\n• staff responsible for evaluating conformance of the organization’s systems and networks to the cybersecurity architecture\n• staff involved in designing and implementing network segmentation strategies\n• staff responsible for establishing and maintaining cryptographic controls\n\nThese are examples of tools that might be used in ARCHITECTURE domain activities:\n• security testing (dynamic testing, fuzz testing, etc.) tools and methods\n• tools and methods for conducting data controls validation\n• key management tools\n\nAdequacy of resources should be determined on an ongoing basis through regular reviews of the domain program and reviews of domain resources in budgeting activities. It is a common point of concern that there is not enough time to complete cybersecurity program activities. This is addressed primarily through increasing staff and secondarily through increasing funding and tools.\n\nWhen determining the adequacy of staff, also consider whether the cybersecurity program has sufficient capacity so that the individuals that make up the program can regularly attend training, implement and maintain tools, and respond to incidents while conducting day-to-day operations and meeting the cybersecurity objectives of the organization."
},
        'ARCHITECTURE-6c':{
    "titulo": "Up-to-date policies or other organizational directives define requirements for activities in the ARCHITECTURE domain",
    "aclaracion": "Activities in the ARCHITECTURE domain receive documented guidance and direction from the organization in the form of policies or similar directives. Strategic business objectives drive the development of documented policies or other organizational directives to ensure activities support the accomplishment of the organization’s mission.\n\nPolicies or other organizational directives for ARCHITECTURE domain activities may contain:\n• responsibility, authority, and ownership for performing ARCHITECTURE domain activities, such as conducting architectural reviews and managing key management infrastructure\n• requirements for adhering to the cybersecurity architecture\n• procedures, standards, and guidelines for implementing network segmentation\n• procedures, standards, and guidelines for implementing a defined software development process\n• requirements for the frequency of architectural reviews\n• methods for measuring adherence to policy, exceptions granted, and policy violations\n• procedures for the granting and management of exceptions"
},
        'ARCHITECTURE-6d':{
  "titulo": "Responsibility, accountability, and authority for the performance of activities in the ARCHITECTURE domain are assigned to personnel",
  "aclaracion": "The intent of this practice is that specific people (or people in specific roles) are held accountable for ensuring the achievement of expected results of ARCHITECTURE domain activities and that they are given the appropriate authority to act and to perform their assigned responsibilities.\n\nThese are examples of how to formalize responsibility and authority for ARCHITECTURE domain activities:\n• defining roles and responsibilities in policies (see ARCHITECTURE-5c)\n• developing position descriptions and conducting associated performance management activities\n• including process tasks and responsibility for these tasks in position descriptions\n• developing and implementing contractual instruments (including service level agreements) with external entities to establish responsibility and authority for performing ARCHITECTURE domain tasks on outsourced functions\n• including ARCHITECTURE domain tasks in measuring performance of external entities against contractual instruments\n\nAdditionally, consider how the knowledge developed by personnel within this domain should be managed and shared. This includes determining what processes and tools should be used for knowledge sharing and identifying who will be responsible for making the best use of internal knowledge."
},
        'ARCHITECTURE-6e':{
  "titulo": "Personnel performing activities in the ARCHITECTURE domain have the skills and knowledge needed to perform their assigned responsibilities",
  "aclaracion": "The organization must identify the skills and knowledge needed to perform ARCHITECTURE domain activities and identify skill and knowledge gaps in existing personnel. The organization can address gaps either by hiring qualified personnel or training existing personnel. It is important to note that managing and securing many technologies (such as virtualized or cloud-based environments) require specific training in specialized equipment and practices. Care should be taken to ensure that the level of skills and knowledge of personnel managing and securing specialized technologies is commensurate with the importance of and risk posed by those technologies.\n\nAdditionally, skill and knowledge assessments should be repeated as operational environments change over time.\n\nFor example, in the ARCHITECTURE domain, skills and knowledge are needed for\n• designing a cybersecurity architecture\n• evaluating conformance of systems and networks to the cybersecurity architecture\n• managing key management infrastructure\n• implementing network segmentation\n\nAdditionally, consider how the knowledge developed by personnel within this domain should be managed and shared. This includes determining what processes and tools should be used for knowledge sharing and identifying who will be responsible for making the best use of internal knowledge."
},
        'ARCHITECTURE-6f':{
  "titulo": "The effectiveness of activities in the ARCHITECTURE domain is evaluated and tracked",
  "aclaracion": "The organization should measure the performance of ARCHITECTURE activities to ensure they are being performed as described in plans, policies, and procedures for the ARCHITECTURE domain. Appropriate metrics should be developed and collected to detect deviations in performance and measure the extent to which ARCHITECTURE domain activities are achieving their intended purpose."
},})

raw_descripcion_c2m2.update({
        'PROGRAM-1a':{
  "titulo": "The organization has a cybersecurity program strategy, which may be developed and managed in an ad hoc manner",
  "aclaracion": "The organization develops, implements, and maintains a cybersecurity program strategy that, in its simplest form, includes a list of cybersecurity objectives and related actions, activities, and tasks and a plan to implement them. For a C2M2-based program, areas of activity in the strategy could align with C2M2 domains and objectives. For example, one area of activity would be identifying and responding to cyber risks that affect the function’s assets and services. Further detail would describe how this activity is to be accomplished (again, aligning with C2M2 practices, but providing more details about how the practices are to be implemented in the function, such as use of a particular risk management framework)."
},
        'PROGRAM-1b':{
  "titulo": "The cybersecurity program strategy defines goals and objectives for the organization’s cybersecurity activities",
  "aclaracion": "In its simplest form, the cybersecurity program strategy should include a list of goals and objectives and at least a high-level plan for the actions, activities, and tasks that must be performed to meet them. These objectives should support the achievement and ongoing improvement of an appropriate cybersecurity posture and support the accomplishment of overall organizational strategic objectives.\n\nThese are examples of a cybersecurity goal and related objectives:\n\nGoal: Minimize the impact of cybersecurity incidents on customers.\n\nObjectives:\n• Maintain commitment to customers by safeguarding their sensitive information from cyber risk and responding competently and appropriately to minimize impact when incidents occur.\n• Support the availability of services through the quick detection of cybersecurity incidents that may lead to service interruptions and by expeditiously responding to those events."
},
        'PROGRAM-1c':{
  "titulo": "The cybersecurity program strategy and priorities are documented and aligned with the organization’s mission, strategic objectives, and risk to critical infrastructure",
  "aclaracion": "The cybersecurity program strategy is developed as part of the organization’s strategic business planning and specifically addresses the actions, activities, and tasks that must be performed to support achievement of the organization’s strategic objectives and to manage risks to critical infrastructure within the organization’s risk tolerances and appetite."
},
        'PROGRAM-1d':{
  "titulo": "The cybersecurity program strategy defines the organization’s approach to provide program oversight and governance for cybersecurity activities",
  "aclaracion": "Governance is a process of providing strategic direction for the organization while ensuring that it meets its obligations, appropriately manages risk, and efficiently uses finances and human resources to ensure that the cybersecurity program supports and sustains strategic objectives. Governance is focused on providing oversight of the cybersecurity program, not performing or managing process tasks to completion. For example, the process of overseeing the identification, definition, and inventorying of high-value assets is a governance task, while performing these tasks is part of asset management.\n\nProgram oversight and governance might be achieved through:\n• a formal cybersecurity oversight committee\n• establishing C2M2 as standard for cybersecurity program evaluation\n• identifying and documenting the areas of the organization and the assets that are within the purview of the cybersecurity program and those that are not\n• identifying whether data governance and data protection are to be managed as part of the cybersecurity program or separately"
},
        'PROGRAM-1e':{
  "titulo": "The cybersecurity program strategy defines the structure and organization of the cybersecurity program",
  "aclaracion": "The program strategy should contain an organization chart or some other descriptive document which includes the cybersecurity program’s structure, the roles in the program, and key activities associated with those roles. For example, a table could be used to describe departments (such as Security Operations Center), subfunctions within departments (such as vulnerability management), activities of the subfunction (such as scanning for, analyzing, and addressing vulnerabilities), and, if applicable, any organization that the subfunction is contracted out to (such as Corporate IT)."
},
        'PROGRAM-1f':{
  "titulo": "The cybersecurity program strategy identifies standards and guidelines intended to be followed by the program",
  "aclaracion": "Standards or guidelines are identified to inform the implementation of practices in the cybersecurity program that will have implications for activities in all C2M2 domains. These may simply be the reference sources the organization consulted when developing the plan for performing the practices. They should include any standards or guidelines required by policy. If the organization is using C2M2 to guide its cybersecurity program activities, C2M2 could be one of the guidelines identified in the program strategy.\n\nOther examples of standards and guidelines are:\n- National Institute of Standards and Technology (NIST) SP 800 guidelines such as 800-53, 800-124, 800-61, 800-82, 800-30\n- NIST Framework for Improving Critical Infrastructure Cybersecurity (CSF)\n- Zero trust security models (for example, NIST SP 800-207)\n- the Center for Internet Security (CIS) Critical Security Controls\n- Control Objectives for Information and Related Technologies (COBIT)\n- International Organization for Standardization (ISO)\n- DOE Cybersecurity Procurement Language for Energy Delivery Systems"
},
        'PROGRAM-1g':{
  "titulo": "The cybersecurity program strategy identifies any applicable compliance requirements that must be satisfied by the program (for example, NERC CIP, TSA Pipeline Security Guidelines, PCI DSS, ISO, DoD CMMC)",
  "aclaracion": "Compliance requirements are typically imposed on the organization by local, state, or federal governments. Different compliance requirements may apply to some but not all assets in-scope for the cybersecurity program. The cybersecurity program should be aware of what compliance requirements must be fulfilled by the program and the scope of each requirement. Listing compliance requirements in the cybersecurity program strategy helps ensure that cybersecurity program stakeholders know what they are held accountable for. For example, a strategy might include a statement that compliance to PCI DSS is required by the cybersecurity program. Organizations should consider the differences in legal and regulatory requirements within the areas in which they operate and how they may conflict with global IT, enterprise-wide IT, or cybersecurity controls.\n\nSome examples of compliance requirements that organizations may need to satisfy include:\n- North American Electric Reliability Corporation (NERC) Critical Infrastructure Protection (CIP) Standards\n- Transportation Security Administration (TSA) Pipeline Security Guidelines\n- Payment Card Industry Data Security Standards (PCI DSS)\n- International Organization for Standardization (ISO)\n- Department of Defense Cybersecurity Maturity Model Certification (DoD CMMC)\n- California Consumer Privacy Act (CCPA)\n- Health Insurance Portability and Accountability Act of 1996 (HIPAA)\n- State- and local-level cybersecurity and privacy laws"
},
        'PROGRAM-1h':{
  "titulo": "The cybersecurity program strategy is updated periodically and according to defined triggers, such as business changes, changes in the operating environment, and changes in the threat profile (THREAT-2e)",
  "aclaracion": "The organization should have a documented process to ensure that certain types of changes trigger an update of the cybersecurity program strategy. An example of a business change that would necessitate an update would be a change in the business that increases its exposure to cyber events, such as entering a new line of business. An example of a change in the operating environment that might necessitate an update would be the acquisition of a new customer management system that uses sensitive information. An example of a change in the threat profile of a utility company that might necessitate an update would be threat reporting that indicates increased cyber-attack activity targeting utilities."
},
        'PROGRAM-2a':{
  "titulo": "Senior management with proper authority provides support for the cybersecurity program, at least in an ad hoc manner",
  "aclaracion": "Having material support from senior management is necessary for implementing a cybersecurity program. The fundamental forms of support are providing resources (people, tools, and funding) and authority to perform cybersecurity activities. To provide such support, the senior managers themselves must have sufficient and relevant authority."
},
        'PROGRAM-2b':{
  "titulo": "The cybersecurity program is established according to the cybersecurity program strategy",
  "aclaracion": "The cybersecurity program is typically responsible for ensuring that the cybersecurity objectives as documented in the cybersecurity program strategy are achieved. For example, the cybersecurity program includes activities to ensure that adequate staff will be available to fulfill the requirements of the program strategy."
},
        'PROGRAM-2c':{
  "titulo": "Senior management sponsorship for the cybersecurity program is visible and active",
  "aclaracion": "Visible and active sponsorship by senior management might include regular communications by senior management about the importance and value of cybersecurity activities, organizational support for establishing and implementing policies or other organizational directives to guide the program, funding awards and recognition programs for staff who make significant contributions toward achieving cybersecurity objectives, and ensuring that cybersecurity concepts are included in contracts with suppliers and business partners."
},
        'PROGRAM-2d':{
  "titulo": "Senior management sponsorship is provided for the development, maintenance, and enforcement of cybersecurity policies",
  "aclaracion": "Policies are an expression of senior managers’ level of commitment to the cybersecurity program. Lack of visible endorsement of cybersecurity policies by senior managers typically renders policies less effective because stakeholders may assume that the policies are not being enforced or that they are simply meant to be used as a guideline rather than a requirement. Senior managers should communicate the importance of cybersecurity policies to the mission and well-being of the organization and express their intention to hold stakeholders responsible for compliance."
},
        'PROGRAM-2e':{
  "titulo": "Responsibility for the cybersecurity program is assigned to a role with sufficient authority",
  "aclaracion": "It’s important that the role that is made responsible for executing the cybersecurity program (such as a chief information security officer) has the necessary and sufficient authority within the organization to carry out program activities and to obtain the necessary resources to support the program."
},
    "PROGRAM-2f": {
  "titulo": "Stakeholders for cybersecurity program management activities are identified and involved",
  "aclaracion": "Stakeholders of the cybersecurity program are identified and involved in the performance of practices. This could include stakeholders from within the function, from across the organization, or from outside the organization, depending on how the organization implemented the practices. Stakeholders might include project managers, business process owners, and owners of affected assets and services, as well as staff involved in cybersecurity activities. Identification of stakeholders and their appropriate involvement should be documented in some way, such as in position descriptions or team charters."
},
        'PROGRAM-2g':{
  "titulo": "Cybersecurity program activities are periodically reviewed to ensure that they align with the cybersecurity program strategy",
  "aclaracion": "There should be a process in place to periodically evaluate cybersecurity program activities to ensure that they continue to support the goals and objectives of the cybersecurity program strategy. Activities that don’t contribute to the accomplishment of those goals and objectives should be evaluated to determine whether they should be continued. Any gaps in fulfillment of the objectives should also be addressed."
},
        'PROGRAM-2h':{
  "titulo": "Cybersecurity activities are independently reviewed to ensure conformance with cybersecurity policies and procedures, periodically and according to defined triggers, such as process changes",
  "aclaracion": "The purpose of this practice is to provide additional assurance that cybersecurity activities are being performed as specified by the organization’s cybersecurity policies and procedures. The evaluation must be independent; that is, conducted by reviewers from outside the cybersecurity program under direction from the organization's governing body. Those directly involved in program activities cannot perform the evaluation or render an opinion on the program’s effectiveness. Such evaluations may be done through internal and external audits, post-event reviews, and capability appraisals and should be initiated by and accountable to the board of directors or a similar group. Advanced cybersecurity techniques such as threat hunting and active defense can be used to provide insight into the performance of the overall cybersecurity program."
},
        'PROGRAM-2i':{
  "titulo": "The cybersecurity program addresses and enables the achievement of legal and regulatory compliance, as appropriate",
  "aclaracion": "The organization should have personnel who are responsible for ensuring that it is aware of all regulatory compliance obligations that it is subject to from governments and other sources. Cybersecurity program objectives should align with and support the meeting of any of those obligations that are relevant to cybersecurity, and the program should develop and implement the proper procedures and activities to ensure compliance in a timely and accurate manner."
},
        'PROGRAM-2j':{
  "titulo": "The organization collaborates with external entities to contribute to the development and implementation of cybersecurity standards, guidelines, leading practices, lessons learned, and emerging technologies",
  "aclaracion": "In addition to maintaining awareness of any industry cybersecurity standards that the organization is obligated to comply with (such as the North American Energy Reliability Corporation Critical Infrastructure Protection standard), the organization should assign responsibility to selected personnel to contribute to industry efforts to develop cybersecurity practices or guidelines. For example, the Payment Card Industry practices were developed by stakeholders in the credit card industry for voluntary implementation."
},
        'PROGRAM-3a':{
  "titulo": "Documented procedures are established, followed, and maintained for activities in the PROGRAM domain",
  "aclaracion": "The activities in the PROGRAM domain are formally documented in some way (such as standard operating procedures, process flow diagrams, RACI charts, and swim lane diagrams). The activities are intentionally designed or described to serve the organization rather than being ad hoc. Documenting procedures helps ensure that they are repeatable and produce expected outcomes. The level of detail included in documentation should be a sufficient to enable consistent performance of domain activities by different people and new employees assuming relevant domain experience and sufficient on-board training. Also, procedure documentation is made available to and is used by relevant personnel. The documentation is updated as needed to reflect changes in the organizational or operational environment. Additionally, organizations may consider including exceptions procedures in documented practices to ensure that the organization reacts appropriately to unexpected events or situations."
},
        'PROGRAM-3b':{
  "titulo": "Adequate resources (people, funding, and tools) are provided to support activities in the PROGRAM domain",
  "aclaracion": "When determining the adequacy of resources, it may help to consider whether there are any PROGRAM domain activities not currently being performed that the organization would perform if it had additional people, funding, or tools. An additional consideration may be whether the organization has implemented all practices it has targeted for implementation and whether additional resources are necessary to address potential gaps. Adequate resources are provided in the form of people, funding, and tools to ensure that PROGRAM domain practices can be performed as intended. This includes both initiation and ongoing maintenance of a cybersecurity program. The performance of this practice can be evaluated by determining whether any desired practices have not been implemented due to a shortage of resources.\n\nThese are examples of people involved in PROGRAM domain activities:\n• staff responsible for collection and analysis of threat information\n• staff responsible for developing threat profiles\n• staff responsible for performing vulnerability assessments\n\nThese are examples of tools that might be used in PROGRAM domain activities:\n• techniques and tools for creating threat profiles\n• tools for performing vulnerability assessments\n• vulnerability databases\n\nAdequacy of resources should be determined on an ongoing basis through regular reviews of the domain program and reviews of domain resources in budgeting activities. It is a common point of concern that there is not enough time to complete cybersecurity program activities. This is addressed primarily through increasing staff and secondarily through increasing funding and tools.\n\nWhen determining the adequacy of staff, also consider whether the cybersecurity program has sufficient capacity so that the individuals that make up the program can regularly attend training, implement and maintain tools, and respond to incidents while conducting day-to-day operations and meeting the cybersecurity objectives of the organization."
},
        'PROGRAM-3c':{
  "titulo": "Up-to-date policies or other organizational directives define requirements for activities in the PROGRAM domain",
  "aclaracion": "Activities in the PROGRAM domain receive documented guidance and direction from the organization in the form of policies or similar directives. Strategic business objectives drive the development of documented policies or other organizational directives to ensure activities support the accomplishment of the organization’s mission.\n\nPolicies or other organizational directives for PROGRAM domain activities may contain:\n• responsibility, authority, and ownership for performing PROGRAM activities\n• sponsorship statements, such as statements reflecting higher level managers’ commitment to managing cybersecurity\n• list of triggers that initiate independent review of cybersecurity activities\n• methods for measuring adherence to policy, exceptions granted, and policy violations\n• procedures for the granting and management of exceptions"
},
        'PROGRAM-3d':{
  "titulo": "Responsibility, accountability, and authority for the performance of activities in the PROGRAM domain are assigned to personnel",
  "aclaracion": "The intent of this practice is that specific people (or people in specific roles) are held accountable for ensuring the achievement of expected results of PROGRAM domain activities and that they are given the appropriate authority to act and to perform their assigned responsibilities.\n\nThese are examples of how to formalize responsibility and authority for PROGRAM domain activities:\n• defining roles and responsibilities in policies\n• developing position descriptions and conducting associated performance management activities\n• including process tasks and responsibility for these tasks in position descriptions\n• developing and implementing contractual instruments (including service level agreements) with external entities to establish responsibility and authority for performing PROGRAM domain tasks on outsourced functions\n• including PROGRAM domain tasks in measuring performance of external entities against contractual instruments\n\nAdditionally, consider how the knowledge developed by personnel within this domain should be managed and shared. This includes determining what processes and tools should be used for knowledge sharing and identifying who will be responsible for making the best use of internal knowledge."
},
        'PROGRAM-3e':{
  "titulo": "Personnel performing activities in the PROGRAM domain have the skills and knowledge needed to perform their assigned responsibilities",
  "aclaracion": "The organization must identify the skills and knowledge needed to perform PROGRAM domain activities and identify skill and knowledge gaps in existing personnel. The organization can address gaps either by hiring qualified personnel or training existing personnel. It is important to note that managing and securing many technologies (such as virtualized or cloud-based environments) require specific training in specialized equipment and practices. Care should be taken to ensure that the level of skills and knowledge of personnel managing and securing specialized technologies is commensurate with the importance of and risk posed by those technologies.\n\nAdditionally, skill and knowledge assessments should be repeated as operational environments change over time.\n\nFor example, in the PROGRAM domain, skills and knowledge are needed for:\n• developing a cybersecurity program strategy and structure\n• developing, disseminating, and enforcing policy\n• providing adequate resources for implementing the cybersecurity program strategy\n\nAdditionally, consider how the knowledge developed by personnel within this domain should be managed and shared. This includes determining what processes and tools should be used for knowledge sharing and identifying who will be responsible for making the best use of internal knowledge."
},
        'PROGRAM-3f':{
  "titulo": "The effectiveness of activities in the PROGRAM domain is evaluated and tracked",
  "aclaracion": "The organization should measure the performance of PROGRAM activities to ensure they are being performed as described in plans, policies, and procedures for the PROGRAM domain. Appropriate metrics should be developed and collected to detect deviations in performance and measure the extent to which PROGRAM domain activities are achieving their intended purpose."
},
})




# 1. Inicializamos el diccionario limpio que importarán todos tus otros scripts
descripcion_c2m2_ofuscada_temp = {}

# 2. Definimos y precompilamos los filtros Regex para máxima velocidad
#regex_identificadores = re.compile(r'[A-Z]+-\d+[a-z]?')
# Regex mejorada: Atrapa letras mayúsculas que pueden contener guiones internos
regex_identificadores = re.compile(r'[A-Z]+(?:-[A-Z]+)*-\d+[a-z]?')


dominios_c2m2 = [
        # 1. Abreviaturas oficiales en MAYÚSCULAS PURAS
        r'\bASSET\b', r'\bTHREAT\b', r'\bRISK\b', r'\bACCESS\b', 
        r'\bSITUATION\b', r'\bRESPONSE\b', r'\bTHIRD-PARTIES\b', 
        r'\bWORKFORCE\b', r'\bARCHITECTURE\b', r'\bPROGRAM\b',
        
        # 2. Nombres completos oficiales extraídos directo del framework
        r'\bAsset, Change, and Configuration Management\b',
        r'\bThreat and Vulnerability Management\b',
        r'\bRisk Management\b',
        r'\bIdentity and Access Management\b',
        r'\bSituational Awareness\b',
        r'\bEvent and Incident Response, Continuity of Operations\b',
        r'\bThird-Party Risk Management\b',
        r'\bWorkforce Management\b',
        r'\bCybersecurity Architecture\b',
        r'\bCybersecurity Program Management\b'
    ]

# Modificación: Concatenamos una expresión opcional al final de cada patrón
# (?:\s+[dD]omains?)? absorbe cualquier cantidad de espacios seguidos de domain, domains, Domain o Domains.
regex_dominios = [re.compile(d + r'(?:\s+[dD]omains?)?') for d in dominios_c2m2]

# 3. Iteramos sobre los datos crudos y aplicamos la sanitización
for control_id, contenido in raw_descripcion_c2m2.items():
    titulo_limpio = contenido['titulo']
    aclaracion_limpia = contenido['aclaracion']
    
    # Limpiamos identificadores cruzados (ej. PROGRAM-1b)
    titulo_limpio = regex_identificadores.sub('[HIDDEN REFERENCE]', titulo_limpio)
    aclaracion_limpia = regex_identificadores.sub('[HIDDEN REFERENCE]', aclaracion_limpia)
    
    # Limpiamos nombres de dominios explícitos y la palabra domain asociada
    for regex_dom in regex_dominios:
        titulo_limpio = regex_dom.sub('[HIDDEN DOMAIN]', titulo_limpio)
        aclaracion_limpia = regex_dom.sub('[HIDDEN DOMAIN]', aclaracion_limpia)
        
    # Guardamos el resultado en el diccionario final
    descripcion_c2m2_ofuscada_temp[control_id] = {
        'titulo': titulo_limpio,
        'aclaracion': aclaracion_limpia
    }



# Variable 2: Tus definiciones ampliadas
base_dominios_ampliados = {
    "CULTURE AND SOCIETY": (
        """
### DOMAIN: CULTURE AND SOCIETY

**A. CORE DEFINITION (Narrative)**
This domain encapsulates the collective set of values, beliefs, perceptions, and behavioral norms that determine how an institution and its stakeholders approach the protection of information assets. It functions as the organization's "informal operating system," governing the unwritten rules of conduct that dictate whether official security directives are internalized as a shared responsibility or viewed as bureaucratic impediments. Unlike technical controls that enforce limitations, this dimension focuses on the *willingness* of human actors—employees, contractors, suppliers, and customers—to adhere to safe practices even in the absence of direct supervision.

Crucially, this domain addresses the psychological safety required for transparent error reporting. It distinguishes between a punitive environment, where incidents are hidden to avoid blame, and a "just culture," where near-misses are treated as systemic learning opportunities. It extends beyond internal staff to include the external ecosystem, ensuring that third-party vendors and consumers align with the institution's ethical standards regarding data privacy and integrity. The essence of this domain is the conversion of abstract awareness into sustained, reflexive habits, ensuring that the friction introduced by protective measures is socially accepted rather than bypassed through workarounds.

**B. EXAMPLES & OPERATIONAL EVIDENCE (The "What")**
Operational evidence is found in both tangible artifacts and observable social rituals:
* **Behavioral Artifacts:** "Security Champion" charters designating non-IT ambassadors in operational units; gamified training logs showing voluntary participation rates; and climate surveys measuring staff sentiment towards security protocols.
* **Communication Channels:** Town hall meeting agendas where executive leadership explicitly links data protection to mission success; internal newsletters highlighting "catches" of phishing attempts rather than shaming victims; and onboarding modules specifically dedicated to ethical data handling.
* **Feedback Mechanisms:** Anonymous whistleblowing portals for security concerns; "no-fault" incident debriefing reports (post-mortems) focused on process improvement; and performance review templates that include specific weighted criteria for security citizenship.
* **External Alignment:** Supplier codes of conduct requiring adherence to specific cultural expectations regarding data handling, and public-facing privacy manifestos that reassure customers of the institution's commitment to their data safety.

**C. MATURITY PROGRESSION (Levels 1-5)**
* **Level 1 (Non-existent):** Security is viewed solely as a technical obstruction or an IT-exclusive problem. There is no executive modeling of desired behaviors. Fear of retribution leads to the suppression of incident reporting.
* **Level 2 (Informal):** Awareness activities are sporadic, reactive, and driven only by compliance mandates or recent breaches. "Check-the-box" training exists, but operational staff routinely bypass controls to meet productivity targets without management intervention.
* **Level 3 (Defined):** The organization has codified its expected values. Leadership periodically communicates the importance of security. A "Security Champions" network may exist on paper, and basic sanctions/rewards are established, though application may be inconsistent.
* **Level 4 (Managed):** Cultural health is quantified using behavioral metrics (e.g., phishing simulation click-rates, reporting velocity). Feedback loops are active, utilizing survey data to adjust engagement strategies. Gamification and positive reinforcement replace purely punitive measures.
* **Level 5 (Optimized):** Security is part of the institutional DNA. The workforce is proactive, self-policing, and innovates new ways to reduce risk. The organization acts as an industry mentor, exporting its cultural best practices to partners and the sector at large.

**ANTI-PATTERNS (Indicators of Immaturity):**
* **The "Shadow IT" Norm:** A widespread, tacit acceptance of using unauthorized tools because "security is too slow."
* **Executive Exception:** Senior leadership demanding exemptions from protocols (e.g., password rotation, MFA) that apply to the rest of the staff.
* **The Blame Game:** Public shaming of individuals who cause security incidents, resulting in a "silence culture" where threats go unreported.
        """
    ),
    "SITUATIONAL AWARENESS": (
        """
### DOMAIN: SITUATIONAL AWARENESS

**A. CORE DEFINITION (Narrative)**
This domain defines the organization's dynamic capacity to perceive, synthesize, and interpret the status of its security environment in real-time. It transcends passive monitoring (logging events) to achieve active comprehension (understanding meaning). It functions as the central nervous system of the cybersecurity program, aggregating fragmented telemetry from disparate sources—network sensors, endpoints, user identity logs, and external threat feeds—to construct a unified "Common Operating Picture" (COP).

The primary objective of Situational Awareness is to reduce the latency between a digital event and the organizational understanding of its significance. It bridges the semantic gap between technical anomalies (e.g., a specific port scan pattern) and business context (e.g., a threat to the payment processing pipeline). This domain is responsible for answering the critical operational questions: "What is happening now?", "Who is the adversary?", "Which critical functions are implicated?", and "Is this normal?" By fusing internal observation with external intelligence (such as sector-specific indicators of compromise), this capability allows decision-makers to shift from reactive firefighting to proactive maneuvering. It ensures that data is not merely collected but is transformed into actionable intelligence that supports operational defense and strategic resource allocation.

**B. EXAMPLES & OPERATIONAL EVIDENCE (The "What")**
Operational evidence involves the technologies, artifacts, and rituals that facilitate visibility and context:
* **Technological Aggregation:** The active use of Security Information and Event Management (SIEM) or Extended Detection and Response (XDR) platforms that ingest and correlate logs from firewalls, servers, and identity providers to flag complex attack sequences that no single tool could detect in isolation.
* **Intelligence Fusion:** The consumption and integration of external Cyber Threat Intelligence (CTI) feeds (e.g., STIX/TAXII formats) or participation in Information Sharing and Analysis Centers (ISACs) to map internal observations against known Threat Actor Tactics, Techniques, and Procedures (TTPs).
* **Proactive Rituals:** "Threat Hunting" expeditions where analysts formulate hypotheses based on recent intelligence (e.g., "is the latest ransomware variant present in our subnets?") and actively query data lakes for evidence, rather than waiting for an alert.
* **Contextual Visualization:** The production of role-specific dashboards. For analysts: heatmaps of lateral movement attempts mapped to the MITRE ATT&CK framework. For executives: "Traffic Light" status reports translating technical metrics (e.g., vulnerabilities patched) into business risk postures (e.g., "Payment Gateway Resilience").
* **Baseline Establishment:** The use of User and Entity Behavior Analytics (UEBA) to mathematically define "normal" behavior, enabling the detection of subtle deviations (e.g., a finance user accessing large file stores at 3 AM) that traditional signature-based tools would miss.

**C. MATURITY PROGRESSION (Levels 1-5)**
* **Level 1 (Non-existent):** The organization operates in the dark. Visibility is limited to physical observations (e.g., a server is smoking) or user complaints (e.g., "the website is down"). There are no logs, no monitoring, and no awareness of the threat landscape.
* **Level 2 (Informal):** "Siloed" visibility. Individual tools (Antivirus, Firewalls) generate local logs and alerts, but these are decentralized. A sysadmin might check logs only when a problem is reported. There is no correlation between the network view and the endpoint view.
* **Level 3 (Defined):** Centralized ingestion is established. A basic SIEM or log aggregator collects data from key assets. Standard operating procedures define how to review critical alerts. The organization knows what assets it has and monitors their basic up/down and infection status.
* **Level 4 (Managed):** Contextualized awareness. External threat intelligence is correlated with internal logs. The organization understands *why* an alert triggered and *who* might be behind it. Regular threat hunting occurs. Visualizations provide a near real-time view of security posture to leadership.
* **Level 5 (Optimized):** Predictive and cognitive awareness. Automation (SOAR) handles data enrichment instantly. Predictive analytics and machine learning anticipate adversary moves based on global trends. The organization is not just a consumer but a producer of intelligence, sharing insights with the broader community to immunize the sector.

**ANTI-PATTERNS (Indicators of Immaturity):**
* **Alert Fatigue:** Millions of low-fidelity alerts are generated but ignored by overwhelmed staff ("The dashboard is always red").
* **Swivel-Chair Analysis:** Analysts must manually copy-paste IP addresses between five different unrelated consoles to understand a single event.
* **The Black Box:** A reliance on a third-party vendor "black box" that says "you are safe" without the organization having any independent visibility or understanding of its own environment.
        """
    ),
    "STANDARDS AND TECHNOLOGY": (
        """
### DOMAIN: STANDARDS AND TECHNOLOGY

**A. CORE DEFINITION (Narrative)**
This domain constitutes the technical realization of cybersecurity: the rigorous selection, implementation, and maintenance of the hardware, software, and configuration frameworks that enforce protection. It functions as the bridge between abstract control requirements and binary enforcement. "Standards" refer to the adoption of externally validated frameworks (such as NIST CSF, ISO 27001, or CIS Benchmarks) that provide a structured, common language for security posture. "Technology" refers to the specific operational tools—firewalls, endpoint agents, encryption modules, and identity providers—deployed to execute those standards.

The essence of this domain is not merely the procurement of tools ("buying security") but the **disciplined operationalization** of those tools. It addresses the critical distinction between *deployment* and *effectiveness*. A firewall installed with "allow-any" rules represents a failure in this domain, despite the presence of the technology. Therefore, this domain encompasses configuration hardening, interoperability, and the continuous tuning of controls to match the evolving threat landscape. It rejects ad-hoc, "default-settings" implementations in favor of defensible, auditable, and standardized technical environments. It ensures that the digital estate is not just a collection of disparate vendors, but a cohesive ecosystem where controls overlap to provide defense-in-depth, minimizing the attack surface through rigorous adherence to industry best practices.

**B. EXAMPLES & OPERATIONAL EVIDENCE (The "What")**
Operational evidence is found in the specific artifacts of configuration and the active portfolio of defensive tools:
* **Framework Adoption Artifacts:** A "Statement of Applicability" (SoA) mapping internal controls to ISO/IEC 27001 requirements; or a gap analysis document measuring current posture against the NIST Cybersecurity Framework functions (Identify, Protect, Detect, Respond, Recover).
* **Hardening Baselines:** The use of **CIS Benchmarks** to create "Golden Images" for servers and workstations, ensuring that every new asset deploys with unnecessary ports closed, guest accounts disabled, and logging enabled by default.
* **Defensive Stack Integration:** The deployment of **Next-Generation Firewalls (NGFW)** capable of deep packet inspection, coupled with **Endpoint Detection and Response (EDR)** agents that feed telemetry into a central repository.
* **Cryptographic Standards:** The enforcement of specific protocols (e.g., mandating TLS 1.3 for data in transit and AES-256 for data at rest) and the management of the associated keys, rejecting obsolete ciphers (e.g., SSL, SHA-1).
* **Verification Mechanisms:** Automated vulnerability scanners (e.g., Tenable, Qualys) that continuously query the infrastructure to verify that the deployed technology matches the defined standard (e.g., detecting configuration drift).

**C. MATURITY PROGRESSION (Levels 1-5)**
* **Level 1 (Non-existent):** The environment is chaotic. There are no defined standards. Technology is deployed with "out-of-the-box" factory default settings (e.g., default passwords). Security tools are absent or limited to free/legacy consumer-grade antivirus.
* **Level 2 (Informal):** "Tool-centric" but unstandardized. The organization buys expensive technology (e.g., a firewall) but configures it poorly or inconsistently. Different departments use different tools for the same function. Hardening happens only when an administrator remembers to do it.
* **Level 3 (Defined):** Framework alignment. The organization has formally selected a standard (e.g., "We follow NIST CSF"). A standard technology stack is defined (e.g., "All laptops must run Agent X"). Secure configuration baselines are documented and applied during provisioning.
* **Level 4 (Managed):** Quantified compliance. The organization measures the "coverage" and "health" of its technology (e.g., "98% of servers have the EDR agent active"). Deviations from standards are detected via audits. Tech refresh cycles are planned to avoid obsolescence.
* **Level 5 (Optimized):** Automated and self-healing. Infrastructure as Code (IaC) ensures that standards are applied automatically at deployment. Security orchestration allows technology to reconfigure itself in real-time to block threats. The organization contributes to the development of industry standards.

**ANTI-PATTERNS (Indicators of Immaturity):**
* **Shelfware:** Purchasing expensive security software but never fully deploying or configuring it.
* **Defaultitis:** Leaving hardware and software in their factory state (e.g., default admin credentials, unnecessary services running).
* **Magpie Syndrome:** Constantly chasing the "newest" tool while neglecting the foundational configuration of existing systems.
* **Compliance-as-Security:** Implementing a standard only on paper to pass an audit, while the actual technical reality remains insecure.
        """
    ),
    "ARCHITECTURE": (
        """
### DOMAIN: ARCHITECTURE

**A. CORE DEFINITION (Narrative)**
This domain defines the structural design, organization, and interconnection of an institution's digital ecosystem. It represents the "master plan" that dictates how systems, networks, identities, and data flows are arranged to inherently reduce risk. Unlike the implementation of specific tools, Architecture focuses on the **spatial and logical relationships** between components. It translates abstract security principles—such as defense-in-depth, least privilege, and resilience—into concrete, enforceable topologies.

The fundamental objective of this domain is to limit the "blast radius" of a potential compromise. By replacing flat, open networks with segmented and compartmentalized designs, Architecture ensures that an adversary’s entry point does not become a gateway to the entire estate. It encompasses the rigorous definition of trust boundaries (e.g., Zero Trust models), the control of ingress and egress pathways, and the segregation of environments (e.g., development vs. production). Furthermore, it addresses the lifecycle of technical debt, ensuring that legacy constraints do not metastasize into systemic vulnerabilities. This domain transforms security from a reactive layer applied *on top* of systems into an intrinsic property *of* the design itself, ensuring that the infrastructure is defensible by default, scalable, and resilient to failure.

**B. EXAMPLES & OPERATIONAL EVIDENCE (The "What")**
Operational evidence is found in the blueprints, design patterns, and structural controls that govern the environment:
* **Structural Segmentation:** The implementation of **Network Segmentation** and **Micro-segmentation** strategies that isolate critical assets (e.g., Point-of-Sale systems, SWIFT gateways) into secured zones (VLANs, Subnets), preventing lateral movement by attackers.
* **Zero Trust Models:** The shift from perimeter-based security ("trust inside, verify outside") to identity-centric architectures where every access request—user, device, or application—is authenticated and authorized dynamically, regardless of network location.
* **Cloud Landing Zones:** The use of pre-architected **Secure Landing Zones** in cloud environments (e.g., AWS Control Tower, Azure Blueprints) that mandate specific guardrails, VPC peering rules, and identity federation before any workload is provisioned.
* **Application Design Patterns:** The integration of security into software architecture, such as the use of API Gateways for centralized authentication, sidecar proxies for service-mesh security, and "paved road" templates that provide developers with pre-secured infrastructure code.
* **Governance Artifacts:** The existence of an Architecture Review Board (ARB) that evaluates new projects against reference architectures, and the maintenance of **Threat Models** (e.g., STRIDE) that visualize data flows to identify design flaws before code is written.

**C. MATURITY PROGRESSION (Levels 1-5)**
* **Level 1 (Non-existent):** The network is "flat" and chaotic. There is no distinction between critical and non-critical assets. A breach in a guest Wi-Fi network could theoretically allow access to the mainframe. Documentation of the network topology is missing or purely tribal knowledge.
* **Level 2 (Informal):** Perimeter-focused. The organization relies on a "castle-and-moat" design with a strong firewall at the edge but a "soft" internal network. Basic zones (e.g., DMZ) exist for public-facing servers, but internal segmentation is rigid or porous.
* **Level 3 (Defined):** Documented zoning. A formal security architecture exists, defining clear boundaries for Production, Development, and Testing environments. Reference architectures are available for common deployments. Design reviews occur but may be bypassed under pressure.
* **Level 4 (Managed):** Zero Trust adoption. Identity becomes the new perimeter. The organization actively measures the effectiveness of its segmentation (e.g., "percentage of workloads micro-segmented"). Threat modeling is a standard phase in the System Development Life Cycle (SDLC).
* **Level 5 (Optimized):** Dynamic and adaptive. Infrastructure is defined as Code (IaC), allowing the architecture to self-heal and adapt to changing load or threat conditions. Security controls are embedded "by design" into every microservice. The organization utilizes automated "Chaos Engineering" to test architectural resilience.

**ANTI-PATTERNS (Indicators of Immaturity):**
* **The Flat Network:** A topology where all devices (printers, servers, CEO laptops) can communicate directly with each other without restriction.
* **Hardcoded Trust:** Applications that rely on static IP addresses or hardcoded credentials rather than dynamic identity tokens.
* **Spaghetti Infrastructure:** An accumulation of ad-hoc connections, temporary bypasses, and undocumented bridges that bypass security controls.
* **Security as an Afterthought:** Attempting to "bolt on" security controls (like encryption or authentication) only after the system has been fully built and deployed.
        """
    ),
    "THREAT AND VULNERABILITY": (
        """
### DOMAIN: THREAT AND VULNERABILITY

**A. CORE DEFINITION (Narrative)**
This domain encapsulates the organization's dynamic capability to proactively identify, evaluate, and mitigate security weaknesses before they can be exploited by adversaries. It represents the intersection of internal fragility (vulnerability) and external intent (threat). Unlike static configuration checks, this dimension is inherently socio-technical and adversarial; it acknowledges that flaws exist not only in code and silicon but also in business logic, human susceptibility to manipulation, and supplier dependencies.

The central imperative of this domain is the transition from "vulnerability listing" to **risk-based prioritization**. It rejects the unsustainable goal of eliminating every flaw. Instead, it focuses on the continuous discovery of exposure points—ranging from unpatched software and misconfigurations to procedural gaps—and assesses them against the reality of the threat landscape. This requires a fusion of internal telemetry (what is broken?) with external intelligence (what is being exploited in the wild?). The domain governs the operational lifecycle of a flaw: from detection (scanning/reporting) to assessment (scoring based on exploitability and asset criticality) and finally to remediation or the implementation of compensating controls. It ensures that the organization moves faster than the adversary, closing the window of exposure for high-risk vectors while managing operational constraints.

**B. EXAMPLES & OPERATIONAL EVIDENCE (The "What")**
Operational evidence is found in the cyclic artifacts of discovery and the specialized rituals of assessment:
* **Discovery Mechanisms:** The deployment of automated **Vulnerability Scanners** (e.g., Tenable, Qualys) that continuously poll infrastructure for known Common Vulnerabilities and Exposures (CVEs), and the use of **Static/Dynamic Application Security Testing (SAST/DAST)** pipelines to catch code flaws before deployment.
* **Adversarial Simulation:** The execution of periodic **Penetration Tests** and **Red Team** exercises where ethical hackers simulate real-world attack paths (e.g., pivoting from a phishing beachhead to domain dominance) to validate defenses beyond theoretical compliance.
* **Crowdsourced Security:** The operation of **Bug Bounty Programs** or Vulnerability Disclosure Policies (VDP) that incentivize external researchers to report novel flaws that internal teams might miss.
* **Design-Phase Analysis:** The practice of **Threat Modeling** (using frameworks like STRIDE or PASTA) during the design phase of new systems to anticipate potential abuse cases and architectural weaknesses before code is written.
* **Remediation Artifacts:** "Patch Management" dashboards tracking Mean Time to Remediate (MTTR); and "Compensating Control" registers documenting temporary mitigations (e.g., WAF rules or network isolation) applied when a vendor patch is unavailable for a critical flaw.

**C. MATURITY PROGRESSION (Levels 1-5)**
* **Level 1 (Non-existent):** Blind and reactive. The organization has no visibility into its security posture. Vulnerabilities are only discovered when they are actively exploited by an attacker (e.g., a ransomware infection). There is no patching cadence.
* **Level 2 (Informal):** Ad-hoc and sporadic. Scans might run once a year for compliance. Remediation is chaotic, often driven by panic over news headlines rather than data. Patching is manual and "best effort," frequently breaking operations due to lack of testing.
* **Level 3 (Defined):** Systematic compliance. A formal Vulnerability Management program exists. Scans run on a schedule (e.g., weekly). Remediation timelines are defined by policy (e.g., "Criticals within 30 days"). Penetration testing occurs annually.
* **Level 4 (Managed):** Risk-centric and contextual. The organization prioritizes remediation based on asset criticality and active threat intelligence (e.g., "Is this CVE being exploited in our sector?"). Mitigation is tracked against strict Service Level Agreements (SLAs).
* **Level 5 (Optimized):** Continuous and predictive. Vulnerability handling is highly automated. Threat modeling is integrated into the DevSecOps pipeline. The organization leverages Bug Bounties to find deep logic flaws. Remediation often occurs in near real-time through automated orchestration.

**ANTI-PATTERNS (Indicators of Immaturity):**
* **The PDF Report Syndrome:** Security teams email 500-page PDF scan reports to sysadmins and consider the job "done," resulting in zero actual remediation.
* **CVSS Blindness:** Prioritizing every "High" severity vulnerability equally, ignoring that one is on an isolated test server and the other is on an internet-facing production gateway.
* **Scan-and-Forget:** Running scans to satisfy an auditor but lacking the resources or processes to fix the findings.
* **The "Unpatchable" Legacy:** Accepting indefinite risk on critical systems because "we are afraid to reboot them," without applying any compensating isolation.
        """
    ),
    "PROGRAM": (
        """
### DOMAIN: PROGRAM

**A. CORE DEFINITION (Narrative)**
This domain defines the central orchestration engine that converts abstract security intent into concrete, coordinated operational capabilities. It represents the "business of security," serving as the structural framework that aligns defensive efforts with the institution's mission, budget, and risk appetite. While other dimensions focus on specific technical or cultural outputs, this domain focuses on the **governance and sustainment** of the overall effort. It answers the fundamental questions of execution: "Who is in charge?", "How is it funded?", "What is the timeline?", and "How do we measure success?"

The essence of this domain is the transition from sporadic, ad-hoc activities to a systematized discipline. It encompasses the establishment of executive accountability (e.g., a Chief Information Security Officer), the definition of clear authorities and responsibilities (RACI), and the rigorous management of resources (CAPEX/OPEX). It acts as the bridge between executive leadership and operational teams, ensuring that security is not merely a technical back-office function but a board-level priority managed with the same rigor as finance or operations. It governs the lifecycle of capabilities, maintaining a multi-year roadmap that sequences improvements based on feasibility and exposure reduction, ensuring that the organization does not just "buy tools" but builds sustainable proficiency.

**B. EXAMPLES & OPERATIONAL EVIDENCE (The "What")**
Operational evidence is found in the high-level governance artifacts, leadership roles, and management rituals that drive the system:
* **Governance Structures:** The chartering of a **Security Steering Committee** comprising cross-functional leaders (Legal, HR, Finance, Operations) that meets quarterly to review progress, approve budgets, and remove roadblocks.
* **Strategic Artifacts:** The existence of a **Multi-Year Roadmap** (e.g., a 3-year Gantt chart) that translates long-term goals into sequenced projects (e.g., "Year 1: Foundation," "Year 2: Integration," "Year 3: Optimization").
* **Resource Allocation:** A dedicated, distinct budget line item for cybersecurity that is defended and tracked separately from general IT spend, ensuring that security initiatives are not cannibalized by operational outages.
* **Performance Measurement:** The production of executive scorecards utilizing **Key Performance Indicators (KPIs)** (e.g., "Mean Time to Remediate," "Patching Coverage") and **Key Risk Indicators (KRIs)** to demonstrate return on investment and capability growth to the board.
* **Role Definition:** Formal job descriptions for security leadership (CISO/ISO) and the implementation of accountability matrices (RACI) that clarify who is responsible, accountable, consulted, and informed for critical processes like incident handling or vendor review.

**C. MATURITY PROGRESSION (Levels 1-5)**
* **Level 1 (Non-existent):** Management is chaotic. There is no designated leader; security is everyone's problem and therefore nobody's problem. Activities are purely reactive to crises. There is no budget; funds are scraped together only after an incident occurs.
* **Level 2 (Informal):** The "Side-Hustle" model. Security is treated as a secondary duty for a general IT administrator. There is no roadmap; tools are bought based on vendor hype rather than strategy. Leadership is unaware of the true security posture.
* **Level 3 (Defined):** Formalization. A dedicated Security Manager or CISO is appointed. A documented program charter and a basic annual plan exist. Roles are defined, and a recurring budget is established, though it may be insufficient for advanced capabilities.
* **Level 4 (Managed):** Metrics-driven execution. The Steering Committee is active and engaged. The program uses quantitative data to justify decisions. Projects are delivered on time and on budget. The organization measures the *effectiveness* of its investments, not just their deployment.
* **Level 5 (Optimized):** Strategic integration. The security program is viewed as a business enabler and competitive differentiator. Innovation is continuous. The CISO acts as a strategic peer to the C-Suite, influencing business direction based on cyber resilience opportunities.

**ANTI-PATTERNS (Indicators of Immaturity):**
* **The "Paper Tiger":** A CISO who has the title but zero budget authority or direct access to the CEO.
* **The Hero Culture:** Relying on one or two "rockstar" engineers to save the day, rather than building scalable processes.
* **Compliance-Driven Myopia:** A program that exists solely to pass an annual audit but shuts down or idles for the other 11 months of the year.
* **IT Subordination:** Placing the security function three layers deep under IT operations, creating a conflict of interest where security concerns are overruled by uptime requirements.
        """
    ),
    "WORKFORCE": (
        """
### DOMAIN: WORKFORCE

**A. CORE DEFINITION (Narrative)**
This domain governs the human system that interfaces with the organization's technological estate. It addresses the entire lifecycle of trust and access for all personnel—including full-time employees, contractors, and third-party specialists—who interact with data and infrastructure. While other dimensions focuses on the *skills* or *values* of these individuals, the Workforce domain focuses on the **structural management, authorization, and accountability** of human resources. It recognizes that the "human firewall" is comprised of individuals who must be rigorously vetted, strictly authorized, and continuously governed to minimize the attack surface.

The essence of this domain is the alignment of human resource processes with security controls. It enforces the "Principle of Least Privilege" not as a theoretical ideal but as an operational mandate, ensuring that access rights are commensurate with specific roles and are immediately revoked when those roles change or terminate. It differentiates between the general user population and high-risk privileged users (system administrators), applying stricter governance to the latter. Ultimately, this dimension seeks to mitigate the "Insider Threat"—whether malicious or accidental—by establishing a control environment where identity is verified, duties are segregated to prevent fraud, and every digital action is attributable to a specific human actor.

**B. EXAMPLES & OPERATIONAL EVIDENCE (The "What")**
Operational evidence is found in the integration of HR workflows with IT controls and the specific artifacts of identity governance:
* **Identity Lifecycle Automation:** The integration of Human Resources Information Systems (HRIS) with Directory Services (e.g., Active Directory/LDAP) to ensure that hiring triggers automated account provisioning and, crucially, termination triggers immediate, automated access revocation ("Kill Switch").
* **Access Control Artifacts:** The maintenance of a **Role-Based Access Control (RBAC)** matrix that maps specific job titles to precise technical permissions, eliminating ad-hoc or "clone-and-own" privilege assignment.
* **Privileged Access Management (PAM):** The use of "vaulting" solutions for administrative credentials, requiring technical staff to "check out" passwords for a limited time, rather than knowing root credentials permanently.
* **Legal and Administrative Controls:** The mandatory execution of **Non-Disclosure Agreements (NDAs)** and **Acceptable Use Policies (AUPs)** prior to granting network access, and the execution of background checks (screening) proportional to the data sensitivity of the role.
* **Segregation of Duties (SoD):** Operational workflows designed so that no single individual can complete a high-impact task alone (e.g., the developer who writes the code cannot be the same account that pushes it to production).

**C. MATURITY PROGRESSION (Levels 1-5)**
* **Level 1 (Non-existent):** Identity anarchy. Accounts are shared generically (e.g., "admin" / "password"). There is no formal onboarding; access is granted based on verbal requests. Offboarding is forgotten, leaving former employees with active access for months.
* **Level 2 (Informal):** Manual and reactive. Access is tied to individuals, not roles. HR notifies IT of terminations via email, often with delays. Basic background checks may occur, but privilege reviews are nonexistent. "Privilege Creep" is rampant as employees change jobs but retain old rights.
* **Level 3 (Defined):** Role-based structure. The organization has defined standard access profiles for common roles. A formal onboarding/offboarding checklist is followed. Unique user IDs are mandatory. Admin accounts are separate from daily user accounts.
* **Level 4 (Managed):** Audited and enforced. Recertification campaigns (Access Reviews) occur quarterly to validate permissions. Least Privilege is actively measured. Insider threat monitoring tools detect anomalous behavior (e.g., mass file downloads).
* **Level 5 (Optimized):** Adaptive and Just-in-Time. Access is zero-standing; privileges are granted dynamically only for the duration of a specific task and then revoked ("Just-in-Time" administration). Behavioral biometrics and AI-driven analytics flag compromised identities in real-time.

**ANTI-PATTERNS (Indicators of Immaturity):**
* **The "Ghost" User:** Active accounts belonging to employees who left the organization months or years ago.
* **The "Super-User" Default:** Granting full administrative rights to every developer or executive "just to avoid permission errors."
* **Shared Identities:** Multiple staff members using a single "FrontDesk" or "Root" login, making individual accountability impossible.
* **Clone Provisioning:** Creating a new user by simply copying *all* access rights from an existing employee ("Make him like Bob"), propagating legacy excessive privileges.
        """
    ),
    "ASSET, CHANGE, AND CONFIGURATION": (
        """
### DOMAIN: ASSET, CHANGE, AND CONFIGURATION

**A. CORE DEFINITION (Narrative)**
This domain establishes the foundational reality of the operational environment: the authoritative visibility into what exists, how it is set up, and how it is allowed to evolve. It operates on the axiom that "one cannot protect what one cannot see." Therefore, its primary function is to maintain a "Single Source of Truth" regarding the institution’s entire digital estate, encompassing hardware, software, cloud services, entitlements, and data repositories. It rejects the chaos of "Shadow IT" in favor of a disciplined lifecycle management approach that governs assets from acquisition through deployment to secure decommissioning and sanitization.

Beyond mere inventory, this domain enforces stability and integrity through rigorous Change and Configuration Management. It treats the IT environment not as a static entity but as a dynamic system where every modification—whether a software patch, a firewall rule update, or a server reboot—introduces potential instability or exposure. Consequently, it mandates that all alterations be subjected to impact assessment, authorization, and testing prior to execution. Simultaneously, it enforces secure "baselines" (desired states) for all systems, ensuring that production environments do not succumb to "configuration drift" over time. This domain provides the granular evidence required to prove that the environment is under control, ensuring that the organization’s technical reality matches its documented intent.

**B. EXAMPLES & OPERATIONAL EVIDENCE (The "What")**
Operational evidence is found in the repositories of record and the strict procedural gates that control the environment:
* **Inventory Systems:** The maintenance of a dynamic **Configuration Management Database (CMDB)** populated by automated discovery agents that map dependencies between servers, applications, and business processes in near real-time.
* **Data Governance Artifacts:** The application of **Data Classification Tags** (e.g., Public, Internal, Restricted) to digital files and databases, and the retention of **Sanitization Certificates** proving that retired hard drives were cryptographically wiped or physically destroyed.
* **Change Control Rituals:** The operation of a **Change Advisory Board (CAB)** that meets weekly to review "Requests for Change" (RFCs), verifying that every proposal includes a back-out (rollback) plan and test evidence before approval.
* **Configuration Baselines:** The use of "Golden Images" or **Infrastructure as Code (IaC)** templates (e.g., Terraform, Ansible) to ensure that every new server starts with a pre-hardened, secure configuration, eliminating manual build errors.
* **Drift Detection:** Automated monitoring tools that alert administrators when a production system’s configuration deviates from the approved baseline (e.g., a port opened manually outside of the change window).

**C. MATURITY PROGRESSION (Levels 1-5)**
* **Level 1 (Non-existent):** Total opacity. The organization does not know how many servers or laptops it owns. "Shadow IT" is the norm. Changes are made "cowboy style" by administrators directly in production without logging or approval, frequently causing outages.
* **Level 2 (Informal):** Static tracking. Assets are tracked in spreadsheets that are perpetually out of date ("The Spreadsheet of Doom"). Configuration depends on the individual preference of the sysadmin building the machine. Change control is verbal and undocumented.
* **Level 3 (Defined):** Baselines and Gates. A CMDB exists but may require manual updates. Standard Operating Procedures (SOPs) define secure build standards. A formal Change Control process is documented, and major changes require written approval. Data is broadly classified.
* **Level 4 (Managed):** Automated and Integrated. Asset discovery is continuous. The CMDB is linked to the ticketing system (ITSM). Deviations from configuration baselines generate alerts. Changes are auditable, and rollback plans are tested.
* **Level 5 (Optimized):** Self-Healing and Immutable. Infrastructure is treated as ephemeral code. Drift is automatically corrected by orchestration tools that revert unauthorized changes. Asset inventory is real-time and context-aware. Decommissioning and data purging are automated based on policy.

**ANTI-PATTERNS (Indicators of Immaturity):**
* **The "Undead" Server:** A server running in the data center that no one logs into, no one owns, and everyone is afraid to turn off "just in case."
* **Cowboy Engineering:** Admins making "quick fixes" directly in production to bypass the "bureaucracy" of change control.
* **Configuration Drift:** A Production environment that looks completely different from the Test environment because patches were applied inconsistently.
* **Excel Dependency:** Relying on a manually updated spreadsheet as the only record of valid users or hardware.
        """
    ),
    "LEGAL AND REGULATORY FRAMEWORK": (
        """
### DOMAIN: LEGAL AND REGULATORY FRAMEWORK

**A. CORE DEFINITION (Narrative)**
This domain constitutes the boundary management between the organization and the external legal, regulatory, and contractual ecosystem. It defines the set of mandatory obligations that shape information security and data privacy requirements, establishing the "rules of engagement" for operating within specific jurisdictions and industries. This dimension is not merely about passive adherence to laws; it is the active translation of external mandates (laws, standards, and contractual clauses) into internal governance routines, controls, and evidence practices.

The essence of this domain is the management of **liability and compliance risk**. It requires the interpretation of complex, often overlapping regimes—such as data protection statutes (GDPR), sector-specific rules (HIPAA, PCI DSS), and civil contractual commitments—and their conversion into enforceable technical and procedural realities. It addresses the "due diligence" required to demonstrate that the organization has met the prevailing standard of care. This domain governs the lifecycle of compliance: from the identification of applicability (extraterritorial reach) to the execution of impact assessments, the management of third-party liability, and the orchestration of legally defensible incident notifications. It serves as the ultimate "check" on the organization’s risk appetite, defining the non-negotiable baselines that cannot be waived by internal management decisions.

**B. EXAMPLES & OPERATIONAL EVIDENCE (The "What")**
Operational evidence is found in the legal artifacts, compliance registers, and specific regulatory workflows:
* **Compliance Registers:** The maintenance of a **Regulatory Obligation Matrix** that maps specific control activities to legal requirements (e.g., mapping encryption controls to Article 32 of GDPR or HIPAA Security Rule citations).
* **Privacy Artifacts:** The operationalization of **Data Protection Impact Assessments (DPIAs)** for high-risk processing, and the maintenance of a "Record of Processing Activities" (RoPA) that serves as the legal inventory of data flows.
* **Contractual Controls:** The systematic inclusion of "Right to Audit" clauses and security schedules in vendor contracts, ensuring that liability for data breaches is legally shared or transferred.
* **Incident Notification Playbooks:** Pre-approved legal scripts and decision trees designed to meet strict reporting timelines (e.g., the 72-hour GDPR window or specific state-level breach notification laws).
* **Certification Evidence:** The maintenance of formal "Attestations of Compliance" (AoC) for standards like **PCI DSS** or ISO 27001 surveillance audit reports, serving as external proof of due care.

**C. MATURITY PROGRESSION (Levels 1-5)**
* **Level 1 (Non-existent):** The organization operates in a state of legal blindness. There is no awareness of which laws apply to its data. Contracts are signed without security review. "Compliance" is non-existent, and the organization is highly vulnerable to fines and lawsuits.
* **Level 2 (Informal):** Reactive and Ad-hoc. Compliance is driven by panic or specific client demands. "We fix it when we get sued or audited." There is basic awareness of major laws (e.g., "we need to be private"), but no documented evidence or consistent controls exist.
* **Level 3 (Defined):** Documented Baseline. The organization has identified its regulatory landscape. Policies reference specific laws. A Data Protection Officer (DPO) or compliance lead is designated. Contracts include standard security language.
* **Level 4 (Managed):** Measured and Audited. Compliance is a continuous program, not a one-time project. **Governance, Risk, and Compliance (GRC)** tools map controls to regulations. Internal audits regularly test compliance. Evidence is gathered proactively, not just during audit season.
* **Level 5 (Optimized):** Integrated and Strategic. "Privacy by Design" is embedded in product development. The organization actively shapes industry standards and regulations. Compliance is automated; technical controls generate real-time evidence of legal adherence. The organization treats regulatory excellence as a competitive market advantage.

**ANTI-PATTERNS (Indicators of Immaturity):**
* **Checkbox Compliance:** Creating policies solely to show an auditor, while operational teams ignore them completely.
* **The "Ostrich" Strategy:** Ignoring foreign regulations (e.g., a US company ignoring GDPR) under the false assumption that they don't apply.
* **Contractual Blindness:** Signing vendor agreements that contain zero security requirements, accepting full liability for the vendor's negligence.
* **The "Legal vs. Security" Wall:** Legal teams drafting policies that are technically impossible for the security team to implement.
        """
    ),
    "INCIDENT DETECTION AND RESPONSE": (
        """
### DOMAIN: INCIDENT DETECTION AND RESPONSE

**A. CORE DEFINITION (Narrative)**
This domain defines the organization's operational "immune system": the structured capability to identify, limit, and survive cybersecurity events. It operates on the unavoidable reality that prevention will eventually fail. Therefore, its primary objective is not solely the avoidance of attacks, but the minimization of their operational and reputational impact through speed and precision. This capability encompasses the entire lifecycle of a crisis: **Preparation** (getting ready), **Detection** (identifying the anomaly), **Analysis** (understanding the scope), **Containment** (stopping the bleeding), **Eradication** (removing the threat), **Recovery** (restoring service), and **Post-Incident Activity** (learning).

Crucially, this domain serves as the bridge between technical firefighting and executive crisis management. It ensures that when an adversary strikes, the organization does not descend into chaos or rely on the ad-hoc heroism of individuals. Instead, it executes a pre-rehearsed choreography that coordinates technical teams (sysadmins, network engineers) with business functions (legal counsel, public relations, executive leadership). It balances the urgent need to restore services with the legal necessity of preserving forensic evidence (chain of custody) for potential prosecution or regulatory reporting. A mature implementation transforms incident handling from a chaotic, stress-driven reaction into a disciplined, measurable business process that systematically reduces "Dwell Time"—the duration an attacker remains undetected—and accelerates "Time to Recovery".

**B. EXAMPLES & OPERATIONAL EVIDENCE (The "What")**
Operational evidence is found in the documentation of readiness and the artifacts generated during active crises:
* **The Master IRP:** A formal **Incident Response Plan (IRP)** that serves as the "break glass in case of emergency" document, defining authority levels (e.g., who can authorize a total network shutdown?) and escalation paths.
* **Operational Playbooks:** Specific, step-by-step guides (Runbooks) for common scenarios—such as "Ransomware Containment," "Business Email Compromise," or "DDoS Mitigation"—ensuring consistency regardless of which analyst is on duty.
* **The CSIRT Structure:** A defined **Computer Security Incident Response Team (CSIRT)** charter that identifies core members and extended stakeholders (e.g., Legal, HR), ensuring clear roles during high-pressure situations.
* **Simulation Artifacts:** Reports from **Tabletop Exercises (TTX)** where executives rehearse decision-making (e.g., "Do we pay the ransom?") in a safe environment, identifying gaps in communication before a real event occurs.
* **Forensic Rigor:** The use of specialized tools for **Digital Forensics** (e.g., disk imaging, memory capture) and strict **Chain of Custody** forms to ensure that evidence collected during an investigation remains admissible in court.
* **Orchestration Logic:** The deployment of **SOAR (Security Orchestration, Automation, and Response)** scripts that automatically isolate infected endpoints or disable compromised user accounts the moment a high-fidelity alert is triggered.

**C. MATURITY PROGRESSION (Levels 1-5)**
* **Level 1 (Non-existent):** Chaotic and blind. There is no plan. Incidents are often discovered by third parties (e.g., customers complaining about fraud) rather than internal detection. Response is panic-driven, often resulting in data destruction (e.g., wiping a server) that ruins forensic evidence.
* **Level 2 (Informal):** Ad-hoc and hero-dependent. A "go-to" person handles all issues based on tribal knowledge. Basic procedures might exist for common issues (e.g., virus removal) but are undocumented. There is no coordinated communication with leadership.
* **Level 3 (Defined):** Structured and practiced. A formal IRP and CSIRT exist. Roles are clearly defined. Tabletop exercises are conducted annually. Playbooks exist for major threat types. The organization knows *who* to call and *what* to do.
* **Level 4 (Managed):** Measured and coordinated. Response is driven by metrics (e.g., "Mean Time to Detect" (MTTD) and "Mean Time to Respond" (MTTR)). Lessons learned sessions (Post-Mortems) are mandatory and result in actual process improvements.
* **Level 5 (Optimized):** Automated and resilient. SOAR technologies handle initial containment in seconds. The organization practices "Chaos Engineering" to test resilience. Threat intelligence informs proactive updates to playbooks. The response capability is a strategic differentiator, assuring customers of service reliability.

**ANTI-PATTERNS (Indicators of Immaturity):**
* **The "Pull the Plug" Reflex:** Panic-shutting down systems without preserving volatile memory, destroying critical evidence of the attacker's origin.
* **Zombie Plans:** An Incident Response Plan that was written five years ago, never tested, and lists contact numbers for employees who have left the company.
* **Silence Culture:** Staff hiding minor incidents to avoid punishment, allowing the attacker to establish persistence and escalate to a major breach later.
* **Executive Micromanagement:** The CEO trying to direct technical firewall changes during a crisis, overriding the trained subject matter experts.
        """
    ),
    "POLICY AND STRATEGY": (
        """
### DOMAIN: POLICY AND STRATEGY

**A. CORE DEFINITION (Narrative)**
This domain constitutes the "legislative and executive" function of the cybersecurity governance model. It defines the organization's institutional intent, establishing the mandatory rules (Policy) and the long-term directional goals (Strategy) that guide security activities. It functions as the foundation of governance, translating abstract business requirements and risk appetite into enforceable expectations. Policies serve as the "law of the land," articulating *what* must be done and *by whom*, independent of specific technologies or temporal constraints. Strategy, conversely, defines the "route," outlining how the organization will evolve its capabilities over time to meet future business objectives.

The essence of this domain is the creation of a coherent, hierarchical framework—ranging from high-level board mandates down to specific operational standards—that eliminates ambiguity. It addresses the "Management Mandate," ensuring that security is not a grassroots technical effort but a directive endorsed by the highest levels of leadership. Furthermore, effective management of this domain requires a rigorous governance lifecycle: policies must be versioned, reviewed for relevance against the changing threat landscape, and communicated effectively to the workforce. It also governs the inevitable friction between security and operations through formalized **Exception Management**, ensuring that deviations from the rules are risk-assessed, authorized, and time-bound rather than ignored.

**B. EXAMPLES & OPERATIONAL EVIDENCE (The "What")**
Operational evidence is found in the hierarchy of governing documents and the formal mechanisms of authorization and exception:
* **The Information Security Policy (ISP):** A foundational "constitution" signed by the CEO or Board, establishing the CISO’s authority and the organization’s commitment to security, independent of specific technical tools.
* **Document Hierarchy Artifacts:** A structured library separating **Policies** (mandatory high-level rules, e.g., "Data must be encrypted"), **Standards** (specific requirements, e.g., "AES-256 is the standard"), and **Procedures** (step-by-step guides).
* **Strategic Alignment Maps:** A strategic plan that explicitly links security initiatives to business drivers (e.g., "To enable the new e-commerce platform, we will implement Consumer Identity Access Management by Q3").
* **Exception Management Workflows:** A formal, auditable process (often a ticketing workflow) where business units request temporary exemptions from policy (e.g., "We need to use legacy protocol X for 3 months"), requiring risk acceptance sign-off by a specific executive.
* **Communication Rituals:** Mandatory "read-and-sign" campaigns for the Acceptable Use Policy (AUP) during onboarding and annually thereafter, providing evidence of workforce acknowledgement.

**C. MATURITY PROGRESSION (Levels 1-5)**
* **Level 1 (Non-existent):** Governance by "Oral Tradition." There are no written rules. Security decisions are made based on tribal knowledge or the personal preferences of the current IT administrator. "Policy" is whatever the loudest person in the room says it is.
* **Level 2 (Informal):** The "Shelfware" Era. Policies exist but were likely copy-pasted from the internet or a template library and sit unread on a SharePoint drive. They are outdated, contradict actual practices, and are not enforced. Strategy is purely reactive to the last incident.
* **Level 3 (Defined):** structured and Communicated. A formal policy hierarchy is approved by leadership and published. A strategic roadmap exists. Roles for policy maintenance are assigned. Employees know where to find the rules.
* **Level 4 (Managed):** Measured and Enforced. Compliance with policy is quantitatively measured (e.g., "% of devices compliant with the Encryption Policy"). Exceptions are tracked and reviewed. The strategy is reviewed quarterly against business changes.
* **Level 5 (Optimized):** Adaptive and Embedded. Policy is "Machine-Readable" where possible (Policy-as-Code), enforcing itself automatically. Strategy is indistinguishable from business strategy; security is seen as a driver of innovation. The framework proactively adapts to new threats without bureaucratic delay.

**ANTI-PATTERNS (Indicators of Immaturity):**
* **The "Zombie" Policy:** A document referenced by auditors that refers to technologies or departments that haven't existed for five years.
* **Executive Immunity:** A culture where policies apply strictly to the general staff, but C-level executives are implicitly or explicitly exempt from rules like password complexity or MFA.
* **The Impossible Mandate:** Writing strict policies (e.g., "Zero vulnerabilities allowed") that are operationally impossible to meet, teaching staff to ignore the rules entirely.
* **Strategy by Procurement:** Confusing "buying a new tool" with having a "security strategy."
        """
    ),
    "KNOWLEDGE AND CAPABILITIES": (
        """
### DOMAIN: KNOWLEDGE AND CAPABILITIES

**A. CORE DEFINITION (Narrative)**
This domain encapsulates the aggregate intellectual and operational proficiency of the organization regarding information security. It represents the collective "brainpower" and "muscle memory" required to execute defensive strategies effectively. Unlike "Awareness," which implies a passive state of recognition, this dimension focuses on **applied competence**: the verifiable ability of personnel to translate theoretical concepts into secure operational realities. It addresses the depth, currency, and distribution of expertise across technical and non-technical roles, ensuring that the organization possesses the necessary cognitive tools to design secure architectures, interpret complex telemetry, and navigate crises.

The essence of this domain is the transition from "tribal knowledge" (reliant on individual heroes) to **institutionalized capability**. It encompasses the entire ecosystem of skill acquisition, retention, and evolution. This includes the rigorous assessment of competency gaps, the deployment of role-specific learning pathways (rather than generic compliance training), and the maintenance of "living knowledge" through documentation and communities of practice. It ensures that developers understand secure coding patterns, administrators can harden infrastructure, and leadership can comprehend risk implications. Ultimately, this domain mitigates the risk of "competency debt," where the organization’s technology stack outpaces its ability to secure it.

**B. EXAMPLES & OPERATIONAL EVIDENCE (The "What")**
Operational evidence is found in the artifacts of learning, skill assessment mechanisms, and knowledge repositories:
* **Role-Based Competency Matrices:** The maintenance of detailed matrices mapping specific job roles (e.g., DevOps Engineer, Legal Counsel) to required security skills (e.g., Secret Management, Breach Notification Laws), distinct from general HR job descriptions.
* **Simulation Environments:** The active utilization of **Cyber Ranges** and **Sandbox Environments** where technical staff practice incident response against live malware or simulated adversaries (Red/Blue Teaming) to build reflex capability without risking production.
* **Structured Learning Paths:** Differentiated training curriculums, such as **Secure Coding Bootcamps** (focusing on OWASP Top 10) for developers, distinct from general anti-phishing training for the wider workforce.
* **Knowledge Repositories:** The existence of dynamic "Runbooks," "Decision Records," and internal Wikis that capture institutional knowledge, ensuring that critical procedures are documented and transferable rather than existing solely in the heads of senior staff.
* **Certification Sponsorship:** Budgetary evidence of sponsoring industry-standard certifications (CISSP, OSCP, CISM) combined with operational requirements for maintaining Continuing Professional Education (CPE) credits.

**C. MATURITY PROGRESSION (Levels 1-5)**
* **Level 1 (Non-existent):** Tribal and Fragile. Knowledge is concentrated in one or two "gurus" (high "Bus Factor"). There is no documentation. If the senior engineer leaves, the organization loses its ability to secure the environment. Training is non-existent.
* **Level 2 (Informal):** Ad-hoc and Compliance-Driven. Training consists of generic, annual "check-the-box" slide decks. Skill acquisition depends entirely on the personal initiative of employees (self-taught). There is no measurement of effectiveness.
* **Level 3 (Defined):** Structured Pathways. A formal training program exists with tracks for different departments. The organization pays for certifications. Knowledge bases exist but may be stale. A basic competency matrix is drafted.
* **Level 4 (Managed):** Measured Proficiency. Capability is quantified (e.g., "80% of developers passed the secure coding challenge"). Cyber Range exercises are regular rituals. Knowledge gaps are actively identified and funded for remediation.
* **Level 5 (Optimized):** Generative and Adaptive. The organization runs an internal "Security Academy." The team contributes to the wider industry (conferences, open source). Knowledge transfer is automated and continuous. The organization anticipates future skill needs (e.g., AI security) and trains proactively.

**ANTI-PATTERNS (Indicators of Immaturity):**
* **The "Death by PowerPoint" Syndrome:** Relying solely on passive, annual compliance videos as the primary method of building capability.
* **The "Bus Factor" Risk:** A panic ensues when a specific staff member goes on vacation because "only Dave knows how the firewall works."
* **Paper Tigers:** Prioritizing the collection of certification badges over the demonstration of actual hands-on keyboard proficiency.
* **One-Size-Fits-All:** Forcing high-level network engineers to sit through basic "what is a password" training while denying them advanced forensic training.
        """
    ),
    "RISK": (
        """
### DOMAIN: RISK

**A. CORE DEFINITION (Narrative)**
This domain constitutes the organization’s analytical engine for decision-making under uncertainty. It defines the structured capability to identify, analyze, evaluate, and treat exposure in a consistent manner, transforming vague anxieties about "security" into quantifiable business calculations. It functions as the universal translator that converts technical signals (e.g., a software flaw) into business language (e.g., financial loss, operational downtime, or reputational harm).

The essence of this domain is the rigorous management of the gap between **Inherent Risk** (the raw exposure level) and **Residual Risk** (the exposure remaining after controls are applied). It rejects the notion of "perfect security" in favor of the **"Risk Appetite"** concept—an explicit definition of how much loss the institution is willing to tolerate in pursuit of its objectives. This domain governs the lifecycle of liability: identifying critical assets via Business Impact Analysis (BIA), assessing threats against those assets, calculating the product of **Likelihood and Impact**, and formally selecting a treatment strategy: Mitigation, Transfer (insurance), Avoidance, or Acceptance. It ensures that "Risk Acceptance" is not a loophole for inaction but a formal, accountable sign-off by a business owner who understands the potential consequences.

**B. EXAMPLES & OPERATIONAL EVIDENCE (The "What")**
Operational evidence is found in the repositories of liability, the mathematical models of exposure, and the formal records of decision-making:
* **The Risk Register:** A centralized, living database (often within a GRC platform) that catalogs every identified risk scenario, assigning it a unique ID, an owner, a current score, and a link to specific treatment plans with deadlines.
* **Business Impact Analysis (BIA):** A foundational study that maps digital assets to critical business functions, quantifying the cost of disruption (e.g., "If System X is down for 4 hours, we lose $50k"), ensuring that protection efforts prioritize value over volume.
* **Risk Treatment Artifacts:** Formal "Risk Acceptance Forms" signed by executive leadership (not IT staff) acknowledging responsibility for unmitigated risks, and "Risk Transfer" contracts (Cyber Insurance policies) that financially hedge against catastrophic events.
* **Assessment Models:** The use of **Quantitative Risk Assessment** methodologies (e.g., FAIR - Factor Analysis of Information Risk) to calculate Probable Maximum Loss (PML) in currency, moving beyond subjective "High/Medium/Low" heatmaps.
* **Third-Party Risk Management (TPRM):** A specific workflow for assessing the exposure introduced by vendors and supply chain partners, ensuring that external dependencies do not bypass internal risk thresholds.

**C. MATURITY PROGRESSION (Levels 1-5)**
* **Level 1 (Non-existent):** The organization operates in "blissful ignorance." Decisions are purely reactive. There is no concept of asset value; a cafeteria menu server is protected with the same (or more) effort as the core banking database. Security is viewed as a binary state (secure/insecure) rather than a gradient of risk.
* **Level 2 (Informal):** Ad-hoc and Subjective. Risk assessments happen only when a client asks for one. They are performed on spreadsheets using "gut feeling" estimations. There is no central register; risks are forgotten as soon as the project meeting ends.
* **Level 3 (Defined):** Methodological Baseline. A formal Risk Management Framework is adopted (e.g., ISO 27005). A Risk Register is established and maintained. A generic "Risk Appetite" is defined. Assessments are regular and follow a standard template.
* **Level 4 (Managed):** Integrated and Quantitative. Risk is embedded in business decisions (e.g., "We cannot launch this product because the residual risk exceeds appetite"). Quantitative modeling replaces guesswork. Key Risk Indicators (KRIs) provide early warning of changing exposure levels.
* **Level 5 (Optimized):** Dynamic and Strategic. Risk management is real-time. Automated telemetry updates risk scores instantly (e.g., "New zero-day exploit detected -> Risk Score for Asset A increases to Critical"). Risk is used as a strategic enabler, allowing the organization to take calculated risks to innovate faster than competitors.

**ANTI-PATTERNS (Indicators of Immaturity):**
* **The "Heatmap Hallucination":** Relying entirely on arbitrary color-coded charts (Red/Yellow/Green) without any data backing the categorization.
* **Risk Acceptance as a Carpet:** Using "Risk Acceptance" as a way to sweep difficult problems under the rug to avoid doing the work, without executive visibility.
* **The "Paper Shield":** Assessing risk solely to satisfy a compliance auditor, creating a register that creates a false sense of security but reflects no operational reality.
* **IT-Centric Risk:** Letting the IT department define business risk, resulting in technical scores (e.g., "Server uptime") that fail to capture business impact (e.g., "Revenue loss").
        """
    )
}






# ==============================================================================
# DEFINICIONES ESTRATÉGICAS - PILARES AIM
# ==============================================================================
# ------------------------------------------------------------------------------
base_pilares_ampliados = {
    "AWARENESS": """
            ### PILLAR: AWARENESS

        **A. CORE DEFINITION (Narrative)**
        Awareness constitutes the cognitive and behavioral layer of the organization’s cybersecurity posture. It serves as the institutional capability to perceive, interpret, and act upon security-related signals across all hierarchy levels and functional roles. Far beyond mere training completion or communication campaigns, this pillar represents the internalization of risk management into the daily heuristics of the workforce. It transforms the human element from a potential vulnerability into a sophisticated sensor network capable of detecting anomalies that automated systems might miss.

        This domain facilitates the operational effectiveness of technical controls by ensuring that users understand *why* constraints exist, thereby reducing the likelihood of bypass behaviors or "shadow IT" adoption. It also acts as the operational execution arm of governance, translating abstract risk decisions into concrete frontline actions. At a mature state, Awareness is characterized by "anticipatory thinking" rather than reactive compliance: personnel proactively recognize early indicators of compromise, challenge unusual requests regardless of the requestor's rank, and comprehend the downstream kinetic or data consequences of seemingly minor digital actions. It involves organizational sensemaking—framing cybersecurity not as obscure technical jargon, but as a critical enabler of mission continuity, safety, and brand trust.

        **B. EXAMPLES & OPERATIONAL EVIDENCE (The "What")**
        Operational evidence is found in the artifacts of culture, the metrics of behavior, and the feedback loops between staff and defense teams:
        * **Reporting Mechanisms:** The active use of "Report Phishing" plugins or dedicated hotlines, where the metric of success is not just the catch rate, but the "Time to Report" (TTR) for novel threats identified by non-security staff.
        * **Simulation Artifacts:** Detailed logs from social engineering campaigns (phishing, vishing, USB drops) that measure resilience and susceptibility trends across different departments, moving beyond pass/fail rates to analyze behavioral vulnerability.
        * **Cultural Rituals:** The integration of "Security Moments" or "Safety Briefings" into the agendas of non-technical operational meetings, and the existence of a "Security Champion" network that embeds registered advocates within business units.
        * **Feedback Loops:** Post-incident surveys or focus groups that assess the workforce's understanding of *why* an incident occurred, demonstrating a shift from blaming individuals to understanding systemic risk.
        * **Role-Based Content:** Training matrices that differentiate between the cognitive needs of a finance officer (fraud detection) versus a software engineer (secure coding principles), ensuring relevance and engagement.

        **C. MATURITY PROGRESSION (Levels 1-5)**
        * **Level 1 (Non-existent):** The workforce is effectively "blind." Security is viewed as solely the responsibility of technical staff. There is no training; knowledge is tribal or non-existent. Risks are ignored until a catastrophic failure occurs.
        * **Level 2 (Informal):** Compliance-driven and reactive. Awareness consists of generic, annual "check-the-box" slide decks focused on liability reduction rather than behavior change. Communication occurs only after an incident (scare tactics). Staff view security as an impediment to productivity.
        * **Level 3 (Defined):** Programmatic and role-based. A formal awareness program exists with a defined curriculum tailored to specific roles. Onboarding includes security expectations. Phishing simulations are conducted regularly, though metrics may still be rudimentary (e.g., just click rates).
        * **Level 4 (Managed):** Behavioral and metric-driven. The organization measures the *impact* of awareness on operations (e.g., reduction in malware infections from email). Feedback loops allow the program to adapt to real-world threats. A "Just Culture" encourages reporting without fear of disproportionate punishment.
        * **Level 5 (Optimized):** Anticipatory and ingrained. Security is a core organizational value, indistinguishable from quality or safety. The workforce self-corrects and proactively identifies new threat vectors. The human sensor network is the primary detection mechanism for complex social engineering attacks.

        **ANTI-PATTERNS (Indicators of Immaturity):**
        * **The "Click-and-Forget" Cycle:** Employees memorize quiz answers to finish mandatory training in minimum time, with zero retention or application.
        * **Discovery by Outsiders:** A pattern where incidents are consistently reported by customers, law enforcement, or the news media before internal staff notice or report them.
        * **Learned Helplessness:** A widespread belief that "hacking is inevitable" or "I am not technical enough," leading to passivity and a failure to engage with security protocols.
    """,
    "INFRASTRUCTURE": """
            ### PILLAR: INFRASTRUCTURE

        **A. CORE DEFINITION (Narrative)**
        Infrastructure represents the tangible, operative reality of cybersecurity: the collection of hardware, software, networks, and architectural mechanisms that materially enforce protection. It acts as the "physics" of the security environment, converting abstract requirements and strategic intent into binary constraints—allow or deny, encrypt or clear, isolate or connect. This domain encompasses the entire lifecycle of technical assets, from the rigorous configuration of servers and cloud containers to the deployment of defensive tools like firewalls, endpoint agents, and identity providers.

        It is not merely the procurement of technology but the discipline of its integration and maintenance. Infrastructure ensures that "Defense in Depth" is an operational fact rather than a theoretical concept. It includes the structural design of networks to limit blast radius (segmentation), the continuous hardening of operating systems against known vulnerabilities, and the provision of reliable telemetry (logging) to make the environment observable. Crucially, this pillar addresses the resilience of the digital estate—ensuring that backup systems are immutable and recovery pathways are tested. It functions as the enforcement layer for organizational directives, ensuring that data flows and access rights are governed by technical controls that persist regardless of human error or fatigue.

        **B. EXAMPLES & OPERATIONAL EVIDENCE (The "What")**
        Operational evidence is found in the configuration states, architectural diagrams, and active control outputs of the environment:
        * **Architectural Artifacts:** Network topology maps demonstrating active segmentation (VLANs, DMZs, Micro-segmentation) that isolate critical assets (e.g., Swift Gateways, OT networks) from general corporate traffic.
        * **Identity Enforcers:** The active operation of Identity and Access Management (IAM) systems enforcing Multi-Factor Authentication (MFA) via hardware tokens or biometrics, and Privileged Access Management (PAM) vaults that rotate administrative credentials automatically.
        * **Configuration Baselines:** "Golden Images" and Infrastructure-as-Code (IaC) templates (e.g., Terraform scripts) that ensure every new server is deployed with a pre-hardened security baseline (CIS Benchmarks), preventing configuration drift.
        * **Resilience Mechanisms:** Immutable backup repositories (Write-Once-Read-Many) that are cryptographically isolated from the production network to prevent ransomware encryption, with logs proving successful restoration tests.
        * **Visibility Tools:** Centralized logging aggregators (SIEM/Data Lakes) that ingest telemetry from endpoints, firewalls, and cloud APIs, providing the raw data necessary for detection and forensic investigation.

        **C. MATURITY PROGRESSION (Levels 1-5)**
        * **Level 1 (Non-existent):** The environment is chaotic and flat. There is no asset inventory; "Shadow IT" is the norm. Devices run on factory-default settings (e.g., "admin/admin"). Networks are unsegmented; a breach in the lobby Wi-Fi grants access to the data center.
        * **Level 2 (Informal):** Tool-centric and reactive. Security technology exists (e.g., Antivirus) but is managed in silos. Patching is manual and sporadic. Backups exist but are rarely tested. Configurations depend on the individual preference of the sysadmin on duty.
        * **Level 3 (Defined):** Standardized and documented. Baseline configurations are defined for all asset classes. A master asset inventory (CMDB) is established. Network zones are clearly architected. Access control follows a documented role-based model.
        * **Level 4 (Managed):** Automated and measurable. Configuration drift is automatically detected. Patching is orchestrated based on risk. The effectiveness of controls (e.g., firewall block rates) is quantified. Disaster recovery is tested against specific RTO/RPO targets.
        * **Level 5 (Optimized):** Immutable and self-healing. Infrastructure is treated as code; compromised servers are automatically terminated and replaced rather than patched. Security controls adapt dynamically to traffic patterns. Resilience is tested through continuous "Chaos Engineering."

        **ANTI-PATTERNS (Indicators of Immaturity):**
        * **Tool Sprawl:** Owning dozens of expensive security tools that are not integrated, properly configured, or monitored ("Shelfware").
        * **The "Flat" Network:** A lack of internal boundaries where lateral movement is unrestricted across the entire organization.
        * **Manual Dependency:** Critical controls (like firewall rule updates or user termination) relying entirely on manual human intervention, leading to lag and errors.
    """,
    "MANAGEMENT": """
            ### PILLAR: MANAGEMENT

        **A. CORE DEFINITION (Narrative)**
        Management constitutes the executive and strategic brain of the cybersecurity ecosystem. It represents the organizational capability to govern, direct, and sustain security not merely as a technical task, but as a critical business function aligned with fiduciary responsibilities. This pillar encompasses the structural mechanisms of decision-making: the definition of authority (who decides?), the assignment of accountability (who answers?), and the allocation of resources (who pays?). It translates external legal obligations and internal risk tolerance into actionable, prioritized direction for the rest of the organization.

        The essence of Management is the systematic reduction of uncertainty. It replaces ad-hoc reactions with formalized governance structures, ensuring that security initiatives are funded, staffed, and executed according to a coherent strategy rather than the whims of individual administrators. It serves as the bridge between the boardroom and the server room, translating technical risk (e.g., "buffer overflow") into business language (e.g., "operational downtime risk"). A mature Management pillar is characterized by "defensible decision-making"—the ability to prove, through documented governance, that the organization acted with due care and diligence. It creates the boundary conditions—policies, budgets, and acceptable use definitions—within which the technical estate and human workforce must operate, ensuring that protection efforts support rather than hinder the institution’s core mission.

        **B. EXAMPLES & OPERATIONAL EVIDENCE (The "What")**
        Operational evidence is found in the artifacts of governance, financial records, and strategic roadmaps:
        * **Governance Charters:** The existence and active minutes of a "Security Steering Committee" comprising cross-functional leadership (Legal, HR, Finance, Operations) that meets quarterly to approve major initiatives and unblock constraints.
        * **Accountability Artifacts:** A formal RACI (Responsible, Accountable, Consulted, Informed) matrix that explicitly assigns ownership for critical domains (e.g., who owns "Third Party Risk"?), preventing the "everyone's problem is nobody's problem" syndrome.
        * **Strategic Roadmaps:** A multi-year Gantt chart or strategic plan that sequences security projects based on risk reduction per dollar spent, demonstrating a shift from reactive purchasing to planned capability maturity.
        * **Performance Scorecards:** Executive dashboards displaying Key Risk Indicators (KRIs) (e.g., "Days to Patch Critical Vulnerabilities") and Key Performance Indicators (KPIs) (e.g., "Budget Utilization"), used to hold operational teams accountable.
        * **Risk Registers:** A centralized, living repository of accepted risks, formally signed off by business owners, serving as the official record of the organization's risk appetite decisions.

        **C. MATURITY PROGRESSION (Levels 1-5)**
        * **Level 1 (Non-existent):** Governance is absent. There is no designated security leader; "security" is a vague concept handled by whoever is available when a crisis hits. No budget is allocated explicitly for protection. Decisions are purely reactive to panic.
        * **Level 2 (Informal):** The "Side-Hustle." Security is assigned as a secondary duty to a general IT manager. Budgets are buried within general IT operational costs. Decisions are driven by vendor sales pitches rather than strategy. Policies may exist but are unapproved or ignored.
        * **Level 3 (Defined):** Formalized Structure. A dedicated CISO or Security Manager is appointed. A discrete security budget line item exists. Policies are approved by leadership. A basic strategy is documented, focusing on compliance and baseline controls.
        * **Level 4 (Managed):** Metrics-Driven. Governance decisions are based on data, not intuition. The organization measures the return on investment (ROI) of security controls. Risk management is integrated into project management lifecycles.
        * **Level 5 (Optimized):** Strategic Value. Security is viewed as a business enabler and competitive differentiator. The management framework proactively adapts to market changes. Security leadership has a seat at the executive table, influencing business strategy before products are designed.

        **ANTI-PATTERNS (Indicators of Immaturity):**
        * **The "Paper Tiger" CISO:** Appointing a security leader with the title but zero financial authority or direct access to the CEO/Board.
        * **Compliance-as-Strategy:** A management approach that focuses solely on passing the annual audit, leaving the organization vulnerable for the other 364 days of the year.
        * **The "Black Hole" Budget:** A lack of visibility into security spending, where requests are denied arbitrarily without reference to risk reduction value.
        * **Crisis-Driven Governance:** An organization where the only time executives discuss security is during an active breach.
    """
}

# ==============================================================================
# MAPA DE HERENCIA (RELACIÓN PADRES -> HIJOS)
# ==============================================================================
herencia_aim = {
    "RISK": ["AWARENESS", "INFRASTRUCTURE", "MANAGEMENT"],
    "POLICY AND STRATEGY": ["AWARENESS", "INFRASTRUCTURE", "MANAGEMENT"],
    "KNOWLEDGE AND CAPABILITIES": ["AWARENESS", "INFRASTRUCTURE", "MANAGEMENT"],
    "INCIDENT DETECTION AND RESPONSE": ["AWARENESS", "MANAGEMENT"],
    "PROGRAM": ["MANAGEMENT", "INFRASTRUCTURE"],
    "STANDARDS AND TECHNOLOGY": ["AWARENESS", "INFRASTRUCTURE"], 
    "CULTURE AND SOCIETY": ["AWARENESS"],
    "SITUATIONAL AWARENESS": ["AWARENESS"],
    "ARCHITECTURE": ["INFRASTRUCTURE"],
    "THREAT AND VULNERABILITY": ["INFRASTRUCTURE"],
    "LEGAL AND REGULATORY FRAMEWORK": ["MANAGEMENT"],
    "WORKFORCE": ["MANAGEMENT"],
    "ASSET, CHANGE, AND CONFIGURATION": ["MANAGEMENT"]
}



# Variable 3: La verdad (Ground Truth)
c2m2_ground_truth = {
'ASSET-1a': ['ASSET, CHANGE, AND CONFIGURATION', 'SITUATIONAL AWARENESS'],
'ASSET-1b': ['THREAT AND VULNERABILITY', 'ASSET, CHANGE, AND CONFIGURATION', 'RISK'],
'ASSET-1c': ['ASSET, CHANGE, AND CONFIGURATION', 'RISK'],
'ASSET-1d': ['THREAT AND VULNERABILITY', 'RISK', 'ASSET, CHANGE, AND CONFIGURATION'],
'ASSET-1e': ['ASSET, CHANGE, AND CONFIGURATION', 'STANDARDS AND TECHNOLOGY'],
'ASSET-1f': ['ASSET, CHANGE, AND CONFIGURATION', 'RISK'],
'ASSET-1g': ['ASSET, CHANGE, AND CONFIGURATION', 'RISK'],
'ASSET-1h': ['ASSET, CHANGE, AND CONFIGURATION', 'STANDARDS AND TECHNOLOGY'],
'ASSET-2a': ['ASSET, CHANGE, AND CONFIGURATION', 'SITUATIONAL AWARENESS'],
'ASSET-2b': ['THREAT AND VULNERABILITY', 'RISK'],
'ASSET-2c': ['ASSET, CHANGE, AND CONFIGURATION', 'POLICY AND STRATEGY'],
'ASSET-2d': ['THREAT AND VULNERABILITY', 'RISK'],
'ASSET-2e': ['ASSET, CHANGE, AND CONFIGURATION', 'STANDARDS AND TECHNOLOGY'],
'ASSET-2f': ['ASSET, CHANGE, AND CONFIGURATION', 'RISK'],
'ASSET-2g': ['ASSET, CHANGE, AND CONFIGURATION', 'RISK'],
'ASSET-2h': ['ASSET, CHANGE, AND CONFIGURATION', 'STANDARDS AND TECHNOLOGY'],
'ASSET-3a': ['ASSET, CHANGE, AND CONFIGURATION'],
'ASSET-3b': ['ASSET, CHANGE, AND CONFIGURATION'],
'ASSET-3c': ['ASSET, CHANGE, AND CONFIGURATION', 'STANDARDS AND TECHNOLOGY'],
'ASSET-3d': ['ASSET, CHANGE, AND CONFIGURATION'],
'ASSET-3e': ['ASSET, CHANGE, AND CONFIGURATION', 'STANDARDS AND TECHNOLOGY'],
'ASSET-4a': ['ASSET, CHANGE, AND CONFIGURATION', 'SITUATIONAL AWARENESS'],
'ASSET-4b': ['ASSET, CHANGE, AND CONFIGURATION'],
'ASSET-4c': ['POLICY AND STRATEGY'],
'ASSET-4d': ['ASSET, CHANGE, AND CONFIGURATION', 'THREAT AND VULNERABILITY'],
'ASSET-4e': ['STANDARDS AND TECHNOLOGY'],
'ASSET-4f': ['ASSET, CHANGE, AND CONFIGURATION', 'INCIDENT DETECTION AND RESPONSE'],
'ASSET-4g': ['ASSET, CHANGE, AND CONFIGURATION'],
'ASSET-4h': ['THREAT AND VULNERABILITY', 'ASSET, CHANGE, AND CONFIGURATION'],
'ASSET-4i': ['INCIDENT DETECTION AND RESPONSE', 'ASSET, CHANGE, AND CONFIGURATION'],
'ASSET-5a': ['PROGRAM', 'ASSET, CHANGE, AND CONFIGURATION'],
'ASSET-5b': ['PROGRAM', 'WORKFORCE', 'ASSET, CHANGE, AND CONFIGURATION'],
'ASSET-5c': ['POLICY AND STRATEGY', 'ASSET, CHANGE, AND CONFIGURATION'],
'ASSET-5d': ['PROGRAM', 'WORKFORCE', 'KNOWLEDGE AND CAPABILITIES'],
'ASSET-5e': ['WORKFORCE', 'KNOWLEDGE AND CAPABILITIES', 'ASSET, CHANGE, AND CONFIGURATION'],
'ASSET-5f': ['PROGRAM', 'ASSET, CHANGE, AND CONFIGURATION', 'RISK'],}

c2m2_ground_truth.update({
        'THREAT-1a': ['THREAT AND VULNERABILITY'],
        'THREAT-1b': ['THREAT AND VULNERABILITY'],
        'THREAT-1c': ['THREAT AND VULNERABILITY'],
        'THREAT-1d': ['INCIDENT DETECTION AND RESPONSE'],
        'THREAT-1e': ['THREAT AND VULNERABILITY'],
        'THREAT-1f': ['THREAT AND VULNERABILITY'],
        'THREAT-1g': ['THREAT AND VULNERABILITY'],
        'THREAT-1h': ['ASSET, CHANGE, AND CONFIGURATION', 'RISK', 'STANDARDS AND TECHNOLOGY'],
        'THREAT-1i': ['CULTURE AND SOCIETY'],
        'THREAT-1j': ['THREAT AND VULNERABILITY'],
        'THREAT-1k': ['STANDARDS AND TECHNOLOGY'],
        'THREAT-1l': ['INCIDENT DETECTION AND RESPONSE'],
        'THREAT-1m': ['INCIDENT DETECTION AND RESPONSE'],
        'THREAT-2a': ['SITUATIONAL AWARENESS'],
        'THREAT-2b': ['SITUATIONAL AWARENESS'],
        'THREAT-2c': ['THREAT AND VULNERABILITY'],
        'THREAT-2d': ['INCIDENT DETECTION AND RESPONSE'],
        'THREAT-2e': ['THREAT AND VULNERABILITY', 'SITUATIONAL AWARENESS'],
        'THREAT-2f': ['SITUATIONAL AWARENESS'],
        'THREAT-2g': ['THREAT AND VULNERABILITY'],
        'THREAT-2h': ['CULTURE AND SOCIETY'],
        'THREAT-2i': ['THREAT AND VULNERABILITY'],
        'THREAT-2j': ['INCIDENT DETECTION AND RESPONSE'],
        'THREAT-2k': ['STANDARDS AND TECHNOLOGY'],
        'THREAT-3a': ['THREAT AND VULNERABILITY', 'KNOWLEDGE AND CAPABILITIES', 'POLICY AND STRATEGY'],
        'THREAT-3b': ['THREAT AND VULNERABILITY', 'WORKFORCE', 'POLICY AND STRATEGY', 'KNOWLEDGE AND CAPABILITIES', 'RISK'],
        'THREAT-3c': ['POLICY AND STRATEGY', 'THREAT AND VULNERABILITY', 'PROGRAM', 'KNOWLEDGE AND CAPABILITIES'],
        'THREAT-3d': ['THREAT AND VULNERABILITY', 'PROGRAM', 'KNOWLEDGE AND CAPABILITIES'],
        'THREAT-3e': ['THREAT AND VULNERABILITY', 'WORKFORCE', 'KNOWLEDGE AND CAPABILITIES'],
        'THREAT-3f': ['THREAT AND VULNERABILITY', 'RISK', 'POLICY AND STRATEGY'],})

c2m2_ground_truth.update({
        'RISK-1a': ['POLICY AND STRATEGY', 'PROGRAM'],
        'RISK-1b': ['POLICY AND STRATEGY', 'PROGRAM'],
        'RISK-1c': ['PROGRAM', 'RISK'],
        'RISK-1d': ['SITUATIONAL AWARENESS', 'PROGRAM'],
        'RISK-1e': ['POLICY AND STRATEGY', 'PROGRAM'],
        'RISK-1f': ['CULTURE AND SOCIETY', 'PROGRAM'],
        'RISK-1g': ['POLICY AND STRATEGY', 'RISK'],
        'RISK-1h': ['POLICY AND STRATEGY', 'PROGRAM'],
        'RISK-2a': ['THREAT AND VULNERABILITY'],
        'RISK-2b': ['STANDARDS AND TECHNOLOGY'],
        'RISK-2c': ['CULTURE AND SOCIETY'],
        'RISK-2d': ['RISK'],
        'RISK-2e': ['RISK'],
        'RISK-2f': ['PROGRAM'],
        'RISK-2g': ['SITUATIONAL AWARENESS'],
        'RISK-2h': ['ASSET, CHANGE, AND CONFIGURATION', 'RISK', 'THREAT AND VULNERABILITY'],
        'RISK-2i': ['THREAT AND VULNERABILITY'],
        'RISK-2j': ['THREAT AND VULNERABILITY'],
        'RISK-2k': ['LEGAL AND REGULATORY FRAMEWORK'],
        'RISK-2l': ['ARCHITECTURE'],
        'RISK-2m': ['SITUATIONAL AWARENESS'],
        'RISK-3a': ['RISK'],
        'RISK-3b': ['STANDARDS AND TECHNOLOGY'],
        'RISK-3c': ['RISK'],
        'RISK-3d': ['THREAT AND VULNERABILITY'],
        'RISK-3e': ['CULTURE AND SOCIETY'],
        'RISK-3f': ['RISK'],
        'RISK-3g': ['SITUATIONAL AWARENESS'],
        'RISK-4a': ['RISK'],
        'RISK-4b': ['STANDARDS AND TECHNOLOGY'],
        'RISK-4c': ['STANDARDS AND TECHNOLOGY'],
        'RISK-4d': ['POLICY AND STRATEGY'],
        'RISK-4e': ['RISK'],
        'RISK-5a': ['RISK', 'POLICY AND STRATEGY', 'KNOWLEDGE AND CAPABILITIES'],
        'RISK-5b': ['WORKFORCE', 'PROGRAM'],
        'RISK-5c': ['POLICY AND STRATEGY'],
        'RISK-5d': ['WORKFORCE'],
        'RISK-5e': ['WORKFORCE', 'KNOWLEDGE AND CAPABILITIES'],
        'RISK-5f': ['RISK'],})

c2m2_ground_truth.update({
        'ACCESS-1a': ['ASSET, CHANGE, AND CONFIGURATION', 'WORKFORCE', 'POLICY AND STRATEGY', 'STANDARDS AND TECHNOLOGY'],
        'ACCESS-1b': ['ASSET, CHANGE, AND CONFIGURATION', 'WORKFORCE', 'STANDARDS AND TECHNOLOGY', 'POLICY AND STRATEGY'],
        'ACCESS-1c': ['WORKFORCE', 'POLICY AND STRATEGY', 'THREAT AND VULNERABILITY'],
        'ACCESS-1d': ['STANDARDS AND TECHNOLOGY', 'POLICY AND STRATEGY', 'RISK', 'THREAT AND VULNERABILITY'],
        'ACCESS-1e': ['ASSET, CHANGE, AND CONFIGURATION', 'THREAT AND VULNERABILITY', 'RISK', 'STANDARDS AND TECHNOLOGY'],
        'ACCESS-1f': ['WORKFORCE', 'ASSET, CHANGE, AND CONFIGURATION', 'RISK', 'POLICY AND STRATEGY'],
        'ACCESS-1g': ['POLICY AND STRATEGY', 'RISK', 'STANDARDS AND TECHNOLOGY', 'THREAT AND VULNERABILITY'],
        'ACCESS-1h': ['STANDARDS AND TECHNOLOGY', 'RISK', 'POLICY AND STRATEGY', 'THREAT AND VULNERABILITY'],
        'ACCESS-1i': ['STANDARDS AND TECHNOLOGY', 'RISK', 'THREAT AND VULNERABILITY', 'POLICY AND STRATEGY'],
        'ACCESS-1j': ['RISK', 'THREAT AND VULNERABILITY', 'STANDARDS AND TECHNOLOGY', 'POLICY AND STRATEGY'],
        'ACCESS-2a': ['ASSET, CHANGE, AND CONFIGURATION', 'STANDARDS AND TECHNOLOGY', 'THREAT AND VULNERABILITY', 'POLICY AND STRATEGY'],
        'ACCESS-2b': ['ASSET, CHANGE, AND CONFIGURATION', 'STANDARDS AND TECHNOLOGY', 'THREAT AND VULNERABILITY', 'POLICY AND STRATEGY'],
        'ACCESS-2c': ['ASSET, CHANGE, AND CONFIGURATION', 'STANDARDS AND TECHNOLOGY', 'POLICY AND STRATEGY', 'RISK'],
        'ACCESS-2d': ['POLICY AND STRATEGY', 'STANDARDS AND TECHNOLOGY', 'ARCHITECTURE', 'RISK'],
        'ACCESS-2e': ['POLICY AND STRATEGY', 'STANDARDS AND TECHNOLOGY', 'RISK', 'ASSET, CHANGE, AND CONFIGURATION'],
        'ACCESS-2f': ['ASSET, CHANGE, AND CONFIGURATION', 'POLICY AND STRATEGY', 'STANDARDS AND TECHNOLOGY', 'RISK'],
        'ACCESS-2g': ['RISK', 'ASSET, CHANGE, AND CONFIGURATION', 'POLICY AND STRATEGY', 'STANDARDS AND TECHNOLOGY'],
        'ACCESS-2h': ['RISK', 'ASSET, CHANGE, AND CONFIGURATION', 'POLICY AND STRATEGY', 'STANDARDS AND TECHNOLOGY'],
        'ACCESS-2i': ['INCIDENT DETECTION AND RESPONSE', 'SITUATIONAL AWARENESS', 'STANDARDS AND TECHNOLOGY', 'RISK'],
        'ACCESS-3a': ['ARCHITECTURE', 'ASSET, CHANGE, AND CONFIGURATION', 'RISK', 'POLICY AND STRATEGY'],
        'ACCESS-3b': ['ASSET, CHANGE, AND CONFIGURATION', 'POLICY AND STRATEGY', 'RISK', 'WORKFORCE'],
        'ACCESS-3c': ['ASSET, CHANGE, AND CONFIGURATION', 'POLICY AND STRATEGY', 'RISK', 'ARCHITECTURE'],
        'ACCESS-3d': ['ASSET, CHANGE, AND CONFIGURATION', 'POLICY AND STRATEGY', 'RISK', 'WORKFORCE'],
        'ACCESS-3e': ['ASSET, CHANGE, AND CONFIGURATION', 'POLICY AND STRATEGY', 'RISK', 'THREAT AND VULNERABILITY', 'WORKFORCE'],
        'ACCESS-3f': ['ASSET, CHANGE, AND CONFIGURATION', 'POLICY AND STRATEGY', 'RISK', 'THREAT AND VULNERABILITY', 'WORKFORCE'],
        'ACCESS-3g': ['ASSET, CHANGE, AND CONFIGURATION', 'POLICY AND STRATEGY', 'RISK', 'WORKFORCE'],
        'ACCESS-3h': ['THREAT AND VULNERABILITY', 'ASSET, CHANGE, AND CONFIGURATION', 'RISK', 'POLICY AND STRATEGY'],
        'ACCESS-3i': ['ASSET, CHANGE, AND CONFIGURATION', 'THREAT AND VULNERABILITY', 'INCIDENT DETECTION AND RESPONSE', 'POLICY AND STRATEGY'],
        'ACCESS-3j': ['INCIDENT DETECTION AND RESPONSE', 'THREAT AND VULNERABILITY', 'ASSET, CHANGE, AND CONFIGURATION', 'POLICY AND STRATEGY'],
        'ACCESS-4a': ['POLICY AND STRATEGY', 'KNOWLEDGE AND CAPABILITIES', 'PROGRAM'],
        'ACCESS-4b': ['PROGRAM', 'WORKFORCE', 'POLICY AND STRATEGY', 'KNOWLEDGE AND CAPABILITIES'],
        'ACCESS-4c': ['POLICY AND STRATEGY', 'PROGRAM', 'LEGAL AND REGULATORY FRAMEWORK'],
        'ACCESS-4d': ['PROGRAM', 'WORKFORCE', 'POLICY AND STRATEGY', 'KNOWLEDGE AND CAPABILITIES'],
        'ACCESS-4e': ['WORKFORCE', 'KNOWLEDGE AND CAPABILITIES', 'PROGRAM'],
        'ACCESS-4f': ['PROGRAM', 'POLICY AND STRATEGY', 'RISK'],})

c2m2_ground_truth.update({
        'SITUATION-1a': ['ASSET, CHANGE, AND CONFIGURATION', 'INCIDENT DETECTION AND RESPONSE'],
        'SITUATION-1b': ['THREAT AND VULNERABILITY', 'INCIDENT DETECTION AND RESPONSE', 'ASSET, CHANGE, AND CONFIGURATION'],
        'SITUATION-1c': ['ASSET, CHANGE, AND CONFIGURATION', 'THREAT AND VULNERABILITY', 'STANDARDS AND TECHNOLOGY'],
        'SITUATION-1d': ['INCIDENT DETECTION AND RESPONSE', 'STANDARDS AND TECHNOLOGY', 'ASSET, CHANGE, AND CONFIGURATION'],
        'SITUATION-1e': ['ARCHITECTURE', 'STANDARDS AND TECHNOLOGY', 'ASSET, CHANGE, AND CONFIGURATION', 'INCIDENT DETECTION AND RESPONSE'],
        'SITUATION-1f': ['RISK', 'STANDARDS AND TECHNOLOGY', 'INCIDENT DETECTION AND RESPONSE', 'ASSET, CHANGE, AND CONFIGURATION'],
        'SITUATION-2a': ['SITUATIONAL AWARENESS', 'INCIDENT DETECTION AND RESPONSE', 'RISK'],
        'SITUATION-2b': ['SITUATIONAL AWARENESS', 'INCIDENT DETECTION AND RESPONSE', 'CULTURE AND SOCIETY'],
        'SITUATION-2c': ['SITUATIONAL AWARENESS', 'ASSET, CHANGE, AND CONFIGURATION', 'POLICY AND STRATEGY'],
        'SITUATION-2d': ['SITUATIONAL AWARENESS', 'THREAT AND VULNERABILITY', 'ARCHITECTURE'],
        'SITUATION-2e': ['INCIDENT DETECTION AND RESPONSE', 'SITUATIONAL AWARENESS', 'STANDARDS AND TECHNOLOGY'],
        'SITUATION-2f': ['THREAT AND VULNERABILITY', 'SITUATIONAL AWARENESS', 'STANDARDS AND TECHNOLOGY'],
        'SITUATION-2g': ['RISK', 'SITUATIONAL AWARENESS', 'ASSET, CHANGE, AND CONFIGURATION'],
        'SITUATION-2h': ['RISK', 'SITUATIONAL AWARENESS'],
        'SITUATION-2i': ['SITUATIONAL AWARENESS', 'THREAT AND VULNERABILITY', 'POLICY AND STRATEGY', 'INCIDENT DETECTION AND RESPONSE'],
        'SITUATION-3a': ['SITUATIONAL AWARENESS', 'POLICY AND STRATEGY'],
        'SITUATION-3b': ['SITUATIONAL AWARENESS', 'THREAT AND VULNERABILITY', 'POLICY AND STRATEGY', 'STANDARDS AND TECHNOLOGY'],
        'SITUATION-3c': ['SITUATIONAL AWARENESS', 'INCIDENT DETECTION AND RESPONSE', 'KNOWLEDGE AND CAPABILITIES', 'POLICY AND STRATEGY'],
        'SITUATION-3d': ['SITUATIONAL AWARENESS', 'POLICY AND STRATEGY', 'INCIDENT DETECTION AND RESPONSE', 'KNOWLEDGE AND CAPABILITIES', 'LEGAL AND REGULATORY FRAMEWORK'],
        'SITUATION-3e': ['SITUATIONAL AWARENESS', 'KNOWLEDGE AND CAPABILITIES'],
        'SITUATION-3f': ['SITUATIONAL AWARENESS', 'STANDARDS AND TECHNOLOGY', 'THREAT AND VULNERABILITY'],
        'SITUATION-3g': ['ARCHITECTURE', 'ASSET, CHANGE, AND CONFIGURATION', 'SITUATIONAL AWARENESS'],
        'SITUATION-4a': ['POLICY AND STRATEGY', 'SITUATIONAL AWARENESS', 'KNOWLEDGE AND CAPABILITIES'],
        'SITUATION-4b': ['SITUATIONAL AWARENESS', 'WORKFORCE', 'POLICY AND STRATEGY'],
        'SITUATION-4c': ['POLICY AND STRATEGY', 'STANDARDS AND TECHNOLOGY', 'SITUATIONAL AWARENESS'],
        'SITUATION-4d': ['POLICY AND STRATEGY', 'WORKFORCE', 'SITUATIONAL AWARENESS'],
        'SITUATION-4e': ['KNOWLEDGE AND CAPABILITIES', 'SITUATIONAL AWARENESS'],
        'SITUATION-4f': ['SITUATIONAL AWARENESS', 'POLICY AND STRATEGY', 'RISK'],})

c2m2_ground_truth.update({
        'RESPONSE-1a': ['INCIDENT DETECTION AND RESPONSE', 'POLICY AND STRATEGY', 'KNOWLEDGE AND CAPABILITIES'],
        'RESPONSE-1b': ['INCIDENT DETECTION AND RESPONSE', 'RISK', 'POLICY AND STRATEGY'],
        'RESPONSE-1c': ['INCIDENT DETECTION AND RESPONSE', 'POLICY AND STRATEGY', 'RISK'],
        'RESPONSE-1d': ['SITUATIONAL AWARENESS', 'THREAT AND VULNERABILITY', 'INCIDENT DETECTION AND RESPONSE'],
        'RESPONSE-1e': ['THREAT AND VULNERABILITY', 'RISK', 'INCIDENT DETECTION AND RESPONSE'],
        'RESPONSE-1f': ['SITUATIONAL AWARENESS', 'INCIDENT DETECTION AND RESPONSE', 'RISK'],
        'RESPONSE-2a': ['INCIDENT DETECTION AND RESPONSE', 'RISK', 'POLICY AND STRATEGY'],
        'RESPONSE-2b': ['INCIDENT DETECTION AND RESPONSE', 'RISK', 'POLICY AND STRATEGY', 'KNOWLEDGE AND CAPABILITIES'],
        'RESPONSE-2c': ['INCIDENT DETECTION AND RESPONSE', 'RISK', 'POLICY AND STRATEGY'],
        'RESPONSE-2d': ['INCIDENT DETECTION AND RESPONSE', 'POLICY AND STRATEGY', 'RISK'],
        'RESPONSE-2e': ['POLICY AND STRATEGY', 'INCIDENT DETECTION AND RESPONSE', 'RISK'],
        'RESPONSE-2f': ['INCIDENT DETECTION AND RESPONSE', 'ASSET, CHANGE, AND CONFIGURATION', 'STANDARDS AND TECHNOLOGY'],
        'RESPONSE-2g': ['INCIDENT DETECTION AND RESPONSE', 'SITUATIONAL AWARENESS', 'LEGAL AND REGULATORY FRAMEWORK'],
        'RESPONSE-2h': ['RISK', 'INCIDENT DETECTION AND RESPONSE', 'POLICY AND STRATEGY'],
        'RESPONSE-2i': ['SITUATIONAL AWARENESS', 'INCIDENT DETECTION AND RESPONSE', 'THREAT AND VULNERABILITY'],
        'RESPONSE-3a': ['PROGRAM', 'WORKFORCE', 'KNOWLEDGE AND CAPABILITIES'],
        'RESPONSE-3b': ['INCIDENT DETECTION AND RESPONSE', 'RISK', 'POLICY AND STRATEGY'],
        'RESPONSE-3c': ['INCIDENT DETECTION AND RESPONSE'],
        'RESPONSE-3d': ['INCIDENT DETECTION AND RESPONSE', 'POLICY AND STRATEGY', 'KNOWLEDGE AND CAPABILITIES', 'LEGAL AND REGULATORY FRAMEWORK'],
        'RESPONSE-3e': ['INCIDENT DETECTION AND RESPONSE', 'POLICY AND STRATEGY', 'PROGRAM', 'WORKFORCE'],
        'RESPONSE-3f': ['INCIDENT DETECTION AND RESPONSE', 'POLICY AND STRATEGY', 'PROGRAM', 'CULTURE AND SOCIETY'],
        'RESPONSE-3g': ['INCIDENT DETECTION AND RESPONSE', 'PROGRAM', 'POLICY AND STRATEGY', 'KNOWLEDGE AND CAPABILITIES'],
        'RESPONSE-3h': ['INCIDENT DETECTION AND RESPONSE', 'KNOWLEDGE AND CAPABILITIES', 'POLICY AND STRATEGY'],
        'RESPONSE-3i': ['INCIDENT DETECTION AND RESPONSE', 'KNOWLEDGE AND CAPABILITIES', 'RISK'],
        'RESPONSE-3j': ['INCIDENT DETECTION AND RESPONSE', 'LEGAL AND REGULATORY FRAMEWORK', 'CULTURE AND SOCIETY'],
        'RESPONSE-3k': ['INCIDENT DETECTION AND RESPONSE', 'KNOWLEDGE AND CAPABILITIES', 'CULTURE AND SOCIETY'],
        'RESPONSE-3l': ['INCIDENT DETECTION AND RESPONSE', 'POLICY AND STRATEGY', 'RISK', 'SITUATIONAL AWARENESS'],})

c2m2_ground_truth.update({
        'RESPONSE-4a': ['INCIDENT DETECTION AND RESPONSE', 'POLICY AND STRATEGY', 'PROGRAM'],
        'RESPONSE-4b': ['ASSET, CHANGE, AND CONFIGURATION', 'RISK', 'STANDARDS AND TECHNOLOGY'],
        'RESPONSE-4c': ['ASSET, CHANGE, AND CONFIGURATION', 'RISK', 'ARCHITECTURE'],
        'RESPONSE-4d': ['INCIDENT DETECTION AND RESPONSE', 'RISK', 'PROGRAM'],
        'RESPONSE-4e': ['INCIDENT DETECTION AND RESPONSE', 'RISK', 'PROGRAM'],
        'RESPONSE-4f': ['ASSET, CHANGE, AND CONFIGURATION', 'INCIDENT DETECTION AND RESPONSE', 'RISK'],
        'RESPONSE-4g': ['ASSET, CHANGE, AND CONFIGURATION', 'INCIDENT DETECTION AND RESPONSE', 'RISK'],
        'RESPONSE-4h': ['INCIDENT DETECTION AND RESPONSE', 'POLICY AND STRATEGY', 'PROGRAM'],
        'RESPONSE-4i': ['INCIDENT DETECTION AND RESPONSE', 'STANDARDS AND TECHNOLOGY', 'ASSET, CHANGE, AND CONFIGURATION', 'PROGRAM'],
        'RESPONSE-4j': ['STANDARDS AND TECHNOLOGY', 'ARCHITECTURE'],
        'RESPONSE-4k': ['ARCHITECTURE', 'THREAT AND VULNERABILITY'],
        'RESPONSE-4l': ['ASSET, CHANGE, AND CONFIGURATION', 'INCIDENT DETECTION AND RESPONSE', 'ARCHITECTURE'],
        'RESPONSE-4m': ['THREAT AND VULNERABILITY', 'RISK', 'INCIDENT DETECTION AND RESPONSE'],
        'RESPONSE-4n': ['RISK', 'INCIDENT DETECTION AND RESPONSE', 'POLICY AND STRATEGY'],
        'RESPONSE-4o': ['PROGRAM', 'RISK', 'INCIDENT DETECTION AND RESPONSE', 'KNOWLEDGE AND CAPABILITIES'],
        'RESPONSE-4p': ['PROGRAM', 'RISK', 'ASSET, CHANGE, AND CONFIGURATION', 'THREAT AND VULNERABILITY'],
        'RESPONSE-5a': ['INCIDENT DETECTION AND RESPONSE', 'POLICY AND STRATEGY', 'KNOWLEDGE AND CAPABILITIES', 'RISK'],
        'RESPONSE-5b': ['INCIDENT DETECTION AND RESPONSE', 'PROGRAM', 'WORKFORCE', 'KNOWLEDGE AND CAPABILITIES'],
        'RESPONSE-5c': ['POLICY AND STRATEGY', 'INCIDENT DETECTION AND RESPONSE', 'RISK', 'PROGRAM'],
        'RESPONSE-5d': ['WORKFORCE', 'INCIDENT DETECTION AND RESPONSE', 'POLICY AND STRATEGY', 'KNOWLEDGE AND CAPABILITIES'],
        'RESPONSE-5e': ['KNOWLEDGE AND CAPABILITIES', 'WORKFORCE', 'INCIDENT DETECTION AND RESPONSE', 'RISK'],
        'RESPONSE-5f': ['INCIDENT DETECTION AND RESPONSE', 'POLICY AND STRATEGY', 'RISK'],})

c2m2_ground_truth.update({
        'THIRD-PARTIES-1a': ['ASSET, CHANGE, AND CONFIGURATION', 'RISK', 'PROGRAM'],
        'THIRD-PARTIES-1b': ['ASSET, CHANGE, AND CONFIGURATION', 'RISK', 'PROGRAM'],
        'THIRD-PARTIES-1c': ['RISK', 'POLICY AND STRATEGY', 'ASSET, CHANGE, AND CONFIGURATION'],
        'THIRD-PARTIES-1d': ['RISK', 'PROGRAM', 'ASSET, CHANGE, AND CONFIGURATION'],
        'THIRD-PARTIES-1e': ['RISK', 'PROGRAM', 'ASSET, CHANGE, AND CONFIGURATION'],
        'THIRD-PARTIES-1f': ['RISK', 'PROGRAM', 'ASSET, CHANGE, AND CONFIGURATION'],
        'THIRD-PARTIES-2a': ['RISK', 'PROGRAM', 'LEGAL AND REGULATORY FRAMEWORK'],
        'THIRD-PARTIES-2b': ['RISK', 'STANDARDS AND TECHNOLOGY', 'PROGRAM'],
        'THIRD-PARTIES-2c': ['RISK', 'STANDARDS AND TECHNOLOGY', 'PROGRAM'],
        'THIRD-PARTIES-2d': ['CULTURE AND SOCIETY', 'LEGAL AND REGULATORY FRAMEWORK', 'RISK'],
        'THIRD-PARTIES-2e': ['RISK', 'THREAT AND VULNERABILITY', 'LEGAL AND REGULATORY FRAMEWORK'],
        'THIRD-PARTIES-2f': ['LEGAL AND REGULATORY FRAMEWORK', 'RISK', 'ASSET, CHANGE, AND CONFIGURATION'],
        'THIRD-PARTIES-2g': ['LEGAL AND REGULATORY FRAMEWORK', 'RISK', 'THREAT AND VULNERABILITY'],
        'THIRD-PARTIES-2h': ['ARCHITECTURE', 'STANDARDS AND TECHNOLOGY', 'THREAT AND VULNERABILITY'],
        'THIRD-PARTIES-2i': ['ASSET, CHANGE, AND CONFIGURATION', 'RISK'],
        'THIRD-PARTIES-2j': ['THREAT AND VULNERABILITY', 'STANDARDS AND TECHNOLOGY'],
        'THIRD-PARTIES-2k': ['ASSET, CHANGE, AND CONFIGURATION', 'THREAT AND VULNERABILITY'],
        'THIRD-PARTIES-2l': ['ASSET, CHANGE, AND CONFIGURATION', 'THREAT AND VULNERABILITY'],
        'THIRD-PARTIES-2m': ['ASSET, CHANGE, AND CONFIGURATION', 'THREAT AND VULNERABILITY'],
        'THIRD-PARTIES-3a': ['POLICY AND STRATEGY', 'PROGRAM', 'CULTURE AND SOCIETY'],
        'THIRD-PARTIES-3b': ['PROGRAM', 'WORKFORCE'],
        'THIRD-PARTIES-3c': ['POLICY AND STRATEGY', 'PROGRAM'],
        'THIRD-PARTIES-3d': ['WORKFORCE', 'PROGRAM'],
        'THIRD-PARTIES-3e': ['WORKFORCE', 'KNOWLEDGE AND CAPABILITIES'],
        'THIRD-PARTIES-3f': ['PROGRAM', 'POLICY AND STRATEGY'],})

c2m2_ground_truth.update({
        'WORKFORCE-1a': ['WORKFORCE', 'LEGAL AND REGULATORY FRAMEWORK'],
        'WORKFORCE-1b': ['WORKFORCE', 'ASSET, CHANGE, AND CONFIGURATION', 'THREAT AND VULNERABILITY'],
        'WORKFORCE-1c': ['WORKFORCE', 'RISK'],
        'WORKFORCE-1d': ['RISK', 'PROGRAM', 'ASSET, CHANGE, AND CONFIGURATION'],
        'WORKFORCE-1e': ['KNOWLEDGE AND CAPABILITIES', 'POLICY AND STRATEGY', 'CULTURE AND SOCIETY'],
        'WORKFORCE-1f': ['WORKFORCE'],
        'WORKFORCE-1g': ['CULTURE AND SOCIETY'],
        'WORKFORCE-2a': ['CULTURE AND SOCIETY'],
        'WORKFORCE-2b': ['CULTURE AND SOCIETY'],
        'WORKFORCE-2c': ['THREAT AND VULNERABILITY'],
        'WORKFORCE-2d': ['WORKFORCE'],
        'WORKFORCE-2e': ['WORKFORCE'],
        'WORKFORCE-2f': ['SITUATIONAL AWARENESS'],
        'WORKFORCE-2g': ['CULTURE AND SOCIETY', 'WORKFORCE'],
        'WORKFORCE-3a': ['PROGRAM', 'WORKFORCE'],
        'WORKFORCE-3b': ['PROGRAM', 'WORKFORCE'],
        'WORKFORCE-3c': ['PROGRAM', 'WORKFORCE'],
        'WORKFORCE-3d': ['PROGRAM'],
        'WORKFORCE-3e': ['PROGRAM'],
        'WORKFORCE-3f': ['WORKFORCE'],})

c2m2_ground_truth.update({
        'WORKFORCE-4a': ['WORKFORCE', 'KNOWLEDGE AND CAPABILITIES'],
        'WORKFORCE-4b': ['KNOWLEDGE AND CAPABILITIES', 'RISK'],
        'WORKFORCE-4c': ['KNOWLEDGE AND CAPABILITIES', 'WORKFORCE'],
        'WORKFORCE-4d': ['WORKFORCE'],
        'WORKFORCE-4e': ['KNOWLEDGE AND CAPABILITIES'],
        'WORKFORCE-4f': ['WORKFORCE', 'KNOWLEDGE AND CAPABILITIES'],
        'WORKFORCE-5a': ['WORKFORCE', 'POLICY AND STRATEGY'],
        'WORKFORCE-5b': ['WORKFORCE', 'PROGRAM'],
        'WORKFORCE-5c': ['POLICY AND STRATEGY', 'WORKFORCE'],
        'WORKFORCE-5d': ['WORKFORCE', 'POLICY AND STRATEGY'],
        'WORKFORCE-5e': ['WORKFORCE', 'KNOWLEDGE AND CAPABILITIES'],
        'WORKFORCE-5f': ['WORKFORCE', 'POLICY AND STRATEGY'],})

c2m2_ground_truth.update({
        'ARCHITECTURE-1a': ['ARCHITECTURE', 'POLICY AND STRATEGY'],
        'ARCHITECTURE-1b': ['ARCHITECTURE', 'PROGRAM'],
        'ARCHITECTURE-1c': ['ARCHITECTURE', 'ASSET, CHANGE, AND CONFIGURATION'],
        'ARCHITECTURE-1d': ['ARCHITECTURE', 'POLICY AND STRATEGY'],
        'ARCHITECTURE-1e': ['ARCHITECTURE', 'CULTURE AND SOCIETY'],
        'ARCHITECTURE-1f': ['ARCHITECTURE', 'POLICY AND STRATEGY'],
        'ARCHITECTURE-1g': ['ARCHITECTURE', 'STANDARDS AND TECHNOLOGY'],
        'ARCHITECTURE-1h': ['PROGRAM', 'ARCHITECTURE'],
        'ARCHITECTURE-1i': ['ARCHITECTURE', 'THREAT AND VULNERABILITY', 'RISK'],
        'ARCHITECTURE-1j': ['RISK', 'THREAT AND VULNERABILITY', 'ARCHITECTURE'],
        'ARCHITECTURE-1k': ['ARCHITECTURE', 'SITUATIONAL AWARENESS'],
        'ARCHITECTURE-2a': ['ARCHITECTURE', 'STANDARDS AND TECHNOLOGY'],
        'ARCHITECTURE-2b': ['ARCHITECTURE', 'STANDARDS AND TECHNOLOGY'],
        'ARCHITECTURE-2c': ['ASSET, CHANGE, AND CONFIGURATION', 'RISK'],
        'ARCHITECTURE-2d': ['ARCHITECTURE', 'STANDARDS AND TECHNOLOGY'],
        'ARCHITECTURE-2e': ['ARCHITECTURE', 'STANDARDS AND TECHNOLOGY'],
        'ARCHITECTURE-2f': ['ARCHITECTURE', 'THREAT AND VULNERABILITY'],
        'ARCHITECTURE-2g': ['STANDARDS AND TECHNOLOGY', 'THREAT AND VULNERABILITY'],
        'ARCHITECTURE-2h': ['ARCHITECTURE', 'STANDARDS AND TECHNOLOGY'],
        'ARCHITECTURE-2i': ['ARCHITECTURE'],
        'ARCHITECTURE-2j': ['ARCHITECTURE'],
        'ARCHITECTURE-2k': ['ASSET, CHANGE, AND CONFIGURATION', 'ARCHITECTURE'],
        'ARCHITECTURE-2l': ['ARCHITECTURE'],})

c2m2_ground_truth.update({
        'ARCHITECTURE-3a': ['ASSET, CHANGE, AND CONFIGURATION', 'ARCHITECTURE'],
        'ARCHITECTURE-3b': ['ASSET, CHANGE, AND CONFIGURATION', 'STANDARDS AND TECHNOLOGY'],
        'ARCHITECTURE-3c': ['POLICY AND STRATEGY', 'ARCHITECTURE'],
        'ARCHITECTURE-3d': ['ARCHITECTURE', 'ASSET, CHANGE, AND CONFIGURATION'],
        'ARCHITECTURE-3e': ['ASSET, CHANGE, AND CONFIGURATION'],
        'ARCHITECTURE-3f': ['ARCHITECTURE'],
        'ARCHITECTURE-3g': ['ASSET, CHANGE, AND CONFIGURATION'],
        'ARCHITECTURE-3h': ['ASSET, CHANGE, AND CONFIGURATION'],
        'ARCHITECTURE-3i': ['ASSET, CHANGE, AND CONFIGURATION'],
        'ARCHITECTURE-3j': ['ARCHITECTURE'],
        'ARCHITECTURE-3k': ['ASSET, CHANGE, AND CONFIGURATION', 'ARCHITECTURE'],
        'ARCHITECTURE-3l': ['ASSET, CHANGE, AND CONFIGURATION'],
        'ARCHITECTURE-3m': ['STANDARDS AND TECHNOLOGY'],
        'ARCHITECTURE-4a': ['STANDARDS AND TECHNOLOGY'],
        'ARCHITECTURE-4b': ['STANDARDS AND TECHNOLOGY', 'ARCHITECTURE'],
        'ARCHITECTURE-4c': ['ASSET, CHANGE, AND CONFIGURATION'],
        'ARCHITECTURE-4d': ['ARCHITECTURE'],
        'ARCHITECTURE-4e': ['STANDARDS AND TECHNOLOGY', 'ARCHITECTURE'],
        'ARCHITECTURE-4f': ['ARCHITECTURE'],
        'ARCHITECTURE-4g': ['STANDARDS AND TECHNOLOGY'],
        'ARCHITECTURE-4h': ['STANDARDS AND TECHNOLOGY', 'RISK'],})

c2m2_ground_truth.update({
        'ARCHITECTURE-5a': ['ARCHITECTURE', 'STANDARDS AND TECHNOLOGY'],
        'ARCHITECTURE-5b': ['ARCHITECTURE', 'ASSET, CHANGE, AND CONFIGURATION', 'LEGAL AND REGULATORY FRAMEWORK'],
        'ARCHITECTURE-5c': ['ARCHITECTURE', 'ASSET, CHANGE, AND CONFIGURATION', 'RISK'],
        'ARCHITECTURE-5d': ['ARCHITECTURE', 'STANDARDS AND TECHNOLOGY', 'RISK'],
        'ARCHITECTURE-5e': ['ARCHITECTURE', 'STANDARDS AND TECHNOLOGY', 'RISK'],
        'ARCHITECTURE-5f': ['ARCHITECTURE', 'THREAT AND VULNERABILITY'],
        'ARCHITECTURE-5g': ['ARCHITECTURE'],
        'ARCHITECTURE-5h': ['ARCHITECTURE'],
        'ARCHITECTURE-6a': ['POLICY AND STRATEGY'],
        'ARCHITECTURE-6b': ['ARCHITECTURE', 'PROGRAM', 'KNOWLEDGE AND CAPABILITIES'],
        'ARCHITECTURE-6c': ['POLICY AND STRATEGY', 'ARCHITECTURE'],
        'ARCHITECTURE-6d': ['ARCHITECTURE', 'WORKFORCE', 'KNOWLEDGE AND CAPABILITIES'],
        'ARCHITECTURE-6e': ['ARCHITECTURE', 'KNOWLEDGE AND CAPABILITIES'],
        'ARCHITECTURE-6f': ['ARCHITECTURE', 'PROGRAM'],})

c2m2_ground_truth.update({
        'PROGRAM-1a': ['PROGRAM'],
        'PROGRAM-1b': ['PROGRAM'],
        'PROGRAM-1c': ['PROGRAM'],
        'PROGRAM-1d': ['PROGRAM'],
        'PROGRAM-1e': ['PROGRAM'],
        'PROGRAM-1f': ['STANDARDS AND TECHNOLOGY'],
        'PROGRAM-1g': ['LEGAL AND REGULATORY FRAMEWORK'],
        'PROGRAM-1h': ['PROGRAM'],
        'PROGRAM-2a': ['PROGRAM'],
        'PROGRAM-2b': ['PROGRAM'],
        'PROGRAM-2c': ['CULTURE AND SOCIETY'],
        'PROGRAM-2d': ['POLICY AND STRATEGY'],
        'PROGRAM-2e': ['PROGRAM'],
        'PROGRAM-2f': ['PROGRAM'],
        'PROGRAM-2g': ['PROGRAM'],
        'PROGRAM-2h': ['POLICY AND STRATEGY'],
        'PROGRAM-2i': ['LEGAL AND REGULATORY FRAMEWORK'],
        'PROGRAM-2j': ['STANDARDS AND TECHNOLOGY'],
        'PROGRAM-3a': ['PROGRAM'],
        'PROGRAM-3b': ['PROGRAM'],
        'PROGRAM-3c': ['POLICY AND STRATEGY'],
        'PROGRAM-3d': ['WORKFORCE'],
        'PROGRAM-3e': ['KNOWLEDGE AND CAPABILITIES'],
        'PROGRAM-3f': ['PROGRAM'],})


if __name__ == "__main__":
    # Esto SOLO se ejecuta si corres "python3 datos.py" directamente en la consola.
    print("--- PRUEBA DE SANITIZACIÓN EN ACCESS-1h ---")
    
    control_prueba = descripcion_c2m2_ofuscada_temp.get('ACCESS-1h')
    
    if control_prueba:
        print("TÍTULO SANITIZADO:")
        print(control_prueba['titulo'])
        print("\n" + "="*50 + "\n")
        print("ACLARACIÓN SANITIZADA:")
        print(control_prueba['aclaracion'])
    else:
        print("❌ Control ACCESS-1h no encontrado en el diccionario.")


print("\n" + "="*50 + "\n")