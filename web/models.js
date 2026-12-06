window.AUAH_MODELS = {
  "bpmn_p01": "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<bpmn:definitions xmlns:bpmn=\"http://www.omg.org/spec/BPMN/20100524/MODEL\"\n                  xmlns:bpmndi=\"http://www.omg.org/spec/BPMN/20100524/DI\"\n                  xmlns:dc=\"http://www.omg.org/spec/DD/20100524/DC\"\n                  xmlns:di=\"http://www.omg.org/spec/DD/20100524/DI\"\n                  id=\"Defs_P01_Instruction_AsIs\"\n                  targetNamespace=\"http://auah.ma/gusi/bpmn\">\n  <bpmn:collaboration id=\"Collab_Instruction_AsIs\">\n    <bpmn:participant id=\"Part_AUAH\" name=\"AUAH — Processus Instruction des Autorisations (As-Is avec rupture ROKHAS)\" processRef=\"Proc_Instruction_AsIs\"/>\n  </bpmn:collaboration>\n  <bpmn:process id=\"Proc_Instruction_AsIs\" isExecutable=\"false\">\n    <bpmn:laneSet id=\"LaneSet_1\">\n      <bpmn:lane id=\"Lane_Usager\" name=\"Demandeur / Architecte (ROKHAS)\">\n        <bpmn:flowNodeRef>Start_Depot</bpmn:flowNodeRef>\n      </bpmn:lane>\n      <bpmn:lane id=\"Lane_Suivi\" name=\"Bureau de Suivi (Rupture Manuelle)\">\n        <bpmn:flowNodeRef>Task_ImpParaphe</bpmn:flowNodeRef>\n        <bpmn:flowNodeRef>Task_Ressaisie</bpmn:flowNodeRef>\n      </bpmn:lane>\n      <bpmn:lane id=\"Lane_Instruction\" name=\"Service Instruction &amp; SIG (DGUR / DET)\">\n        <bpmn:flowNodeRef>Task_VerifSIG</bpmn:flowNodeRef>\n        <bpmn:flowNodeRef>Gw_Avis</bpmn:flowNodeRef>\n        <bpmn:flowNodeRef>Task_AvisFav</bpmn:flowNodeRef>\n        <bpmn:flowNodeRef>Task_AvisDefav</bpmn:flowNodeRef>\n        <bpmn:flowNodeRef>End_Notif</bpmn:flowNodeRef>\n      </bpmn:lane>\n    </bpmn:laneSet>\n    <bpmn:startEvent id=\"Start_Depot\" name=\"Dépôt dossier sur rokhas.ma\">\n      <bpmn:outgoing>Flow_1</bpmn:outgoing>\n    </bpmn:startEvent>\n    <bpmn:manualTask id=\"Task_ImpParaphe\" name=\"Imprimer et parapher la fiche ROKHAS (Rupture papier)\">\n      <bpmn:incoming>Flow_1</bpmn:incoming>\n      <bpmn:outgoing>Flow_2</bpmn:outgoing>\n    </bpmn:manualTask>\n    <bpmn:userTask id=\"Task_Ressaisie\" name=\"Ressaisir manuellement le dossier dans le SI interne AUAH\">\n      <bpmn:incoming>Flow_2</bpmn:incoming>\n      <bpmn:outgoing>Flow_3</bpmn:outgoing>\n    </bpmn:userTask>\n    <bpmn:userTask id=\"Task_VerifSIG\" name=\"Vérifier emprise foncière et règlement PA dans ArcGIS (sans lien ROKHAS)\">\n      <bpmn:incoming>Flow_3</bpmn:incoming>\n      <bpmn:outgoing>Flow_4</bpmn:outgoing>\n    </bpmn:userTask>\n    <bpmn:exclusiveGateway id=\"Gw_Avis\" name=\"Avis de la commission ?\">\n      <bpmn:incoming>Flow_4</bpmn:incoming>\n      <bpmn:outgoing>Flow_Fav</bpmn:outgoing>\n      <bpmn:outgoing>Flow_Defav</bpmn:outgoing>\n    </bpmn:exclusiveGateway>\n    <bpmn:userTask id=\"Task_AvisFav\" name=\"Émettre Avis Favorable + Facturation manuelle\">\n      <bpmn:incoming>Flow_Fav</bpmn:incoming>\n      <bpmn:outgoing>Flow_5</bpmn:outgoing>\n    </bpmn:userTask>\n    <bpmn:userTask id=\"Task_AvisDefav\" name=\"Émettre Avis Défavorable (Non facturé, perte CA)\">\n      <bpmn:incoming>Flow_Defav</bpmn:incoming>\n      <bpmn:outgoing>Flow_6</bpmn:outgoing>\n    </bpmn:userTask>\n    <bpmn:endEvent id=\"End_Notif\" name=\"Notification sur rokhas.ma (Archives limitées à 6 mois)\">\n      <bpmn:incoming>Flow_5</bpmn:incoming>\n      <bpmn:incoming>Flow_6</bpmn:incoming>\n    </bpmn:endEvent>\n    <bpmn:sequenceFlow id=\"Flow_1\" sourceRef=\"Start_Depot\" targetRef=\"Task_ImpParaphe\"/>\n    <bpmn:sequenceFlow id=\"Flow_2\" sourceRef=\"Task_ImpParaphe\" targetRef=\"Task_Ressaisie\"/>\n    <bpmn:sequenceFlow id=\"Flow_3\" sourceRef=\"Task_Ressaisie\" targetRef=\"Task_VerifSIG\"/>\n    <bpmn:sequenceFlow id=\"Flow_4\" sourceRef=\"Task_VerifSIG\" targetRef=\"Gw_Avis\"/>\n    <bpmn:sequenceFlow id=\"Flow_Fav\" name=\"Favorable\" sourceRef=\"Gw_Avis\" targetRef=\"Task_AvisFav\"/>\n    <bpmn:sequenceFlow id=\"Flow_Defav\" name=\"Défavorable\" sourceRef=\"Gw_Avis\" targetRef=\"Task_AvisDefav\"/>\n    <bpmn:sequenceFlow id=\"Flow_5\" sourceRef=\"Task_AvisFav\" targetRef=\"End_Notif\"/>\n    <bpmn:sequenceFlow id=\"Flow_6\" sourceRef=\"Task_AvisDefav\" targetRef=\"End_Notif\"/>\n  </bpmn:process>\n  <bpmndi:BPMNDiagram id=\"BPMNDiagram_P01\">\n    <bpmndi:BPMNPlane id=\"BPMNPlane_P01\" bpmnElement=\"Collab_Instruction_AsIs\">\n      <bpmndi:BPMNShape id=\"Shape_Part_AUAH\" bpmnElement=\"Part_AUAH\" isHorizontal=\"true\">\n        <dc:Bounds x=\"120\" y=\"60\" width=\"1060\" height=\"470\"/>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Lane_Usager\" bpmnElement=\"Lane_Usager\" isHorizontal=\"true\">\n        <dc:Bounds x=\"150\" y=\"60\" width=\"1030\" height=\"120\"/>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Lane_Suivi\" bpmnElement=\"Lane_Suivi\" isHorizontal=\"true\">\n        <dc:Bounds x=\"150\" y=\"180\" width=\"1030\" height=\"130\"/>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Lane_Instruction\" bpmnElement=\"Lane_Instruction\" isHorizontal=\"true\">\n        <dc:Bounds x=\"150\" y=\"310\" width=\"1030\" height=\"220\"/>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Start_Depot\" bpmnElement=\"Start_Depot\">\n        <dc:Bounds x=\"212\" y=\"102\" width=\"36\" height=\"36\"/>\n        <bpmndi:BPMNLabel><dc:Bounds x=\"180\" y=\"142\" width=\"100\" height=\"28\"/></bpmndi:BPMNLabel>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Task_ImpParaphe\" bpmnElement=\"Task_ImpParaphe\">\n        <dc:Bounds x=\"310\" y=\"205\" width=\"150\" height=\"80\"/>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Task_Ressaisie\" bpmnElement=\"Task_Ressaisie\">\n        <dc:Bounds x=\"510\" y=\"205\" width=\"150\" height=\"80\"/>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Task_VerifSIG\" bpmnElement=\"Task_VerifSIG\">\n        <dc:Bounds x=\"510\" y=\"375\" width=\"160\" height=\"80\"/>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Gw_Avis\" bpmnElement=\"Gw_Avis\" isMarkerVisible=\"true\">\n        <dc:Bounds x=\"725\" y=\"390\" width=\"50\" height=\"50\"/>\n        <bpmndi:BPMNLabel><dc:Bounds x=\"705\" y=\"446\" width=\"90\" height=\"28\"/></bpmndi:BPMNLabel>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Task_AvisFav\" bpmnElement=\"Task_AvisFav\">\n        <dc:Bounds x=\"840\" y=\"325\" width=\"160\" height=\"75\"/>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Task_AvisDefav\" bpmnElement=\"Task_AvisDefav\">\n        <dc:Bounds x=\"840\" y=\"435\" width=\"160\" height=\"75\"/>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_End_Notif\" bpmnElement=\"End_Notif\">\n        <dc:Bounds x=\"1082\" y=\"397\" width=\"36\" height=\"36\"/>\n        <bpmndi:BPMNLabel><dc:Bounds x=\"1040\" y=\"438\" width=\"120\" height=\"40\"/></bpmndi:BPMNLabel>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNEdge id=\"Edge_Flow_1\" bpmnElement=\"Flow_1\">\n        <di:waypoint x=\"248\" y=\"120\"/>\n        <di:waypoint x=\"278\" y=\"120\"/>\n        <di:waypoint x=\"278\" y=\"245\"/>\n        <di:waypoint x=\"310\" y=\"245\"/>\n      </bpmndi:BPMNEdge>\n      <bpmndi:BPMNEdge id=\"Edge_Flow_2\" bpmnElement=\"Flow_2\">\n        <di:waypoint x=\"460\" y=\"245\"/>\n        <di:waypoint x=\"510\" y=\"245\"/>\n      </bpmndi:BPMNEdge>\n      <bpmndi:BPMNEdge id=\"Edge_Flow_3\" bpmnElement=\"Flow_3\">\n        <di:waypoint x=\"585\" y=\"285\"/>\n        <di:waypoint x=\"585\" y=\"375\"/>\n      </bpmndi:BPMNEdge>\n      <bpmndi:BPMNEdge id=\"Edge_Flow_4\" bpmnElement=\"Flow_4\">\n        <di:waypoint x=\"670\" y=\"415\"/>\n        <di:waypoint x=\"725\" y=\"415\"/>\n      </bpmndi:BPMNEdge>\n      <bpmndi:BPMNEdge id=\"Edge_Flow_Fav\" bpmnElement=\"Flow_Fav\">\n        <di:waypoint x=\"750\" y=\"390\"/>\n        <di:waypoint x=\"750\" y=\"362\"/>\n        <di:waypoint x=\"840\" y=\"362\"/>\n        <bpmndi:BPMNLabel><dc:Bounds x=\"760\" y=\"344\" width=\"60\" height=\"14\"/></bpmndi:BPMNLabel>\n      </bpmndi:BPMNEdge>\n      <bpmndi:BPMNEdge id=\"Edge_Flow_Defav\" bpmnElement=\"Flow_Defav\">\n        <di:waypoint x=\"750\" y=\"440\"/>\n        <di:waypoint x=\"750\" y=\"472\"/>\n        <di:waypoint x=\"840\" y=\"472\"/>\n        <bpmndi:BPMNLabel><dc:Bounds x=\"755\" y=\"476\" width=\"70\" height=\"14\"/></bpmndi:BPMNLabel>\n      </bpmndi:BPMNEdge>\n      <bpmndi:BPMNEdge id=\"Edge_Flow_5\" bpmnElement=\"Flow_5\">\n        <di:waypoint x=\"1000\" y=\"362\"/>\n        <di:waypoint x=\"1040\" y=\"362\"/>\n        <di:waypoint x=\"1040\" y=\"415\"/>\n        <di:waypoint x=\"1082\" y=\"415\"/>\n      </bpmndi:BPMNEdge>\n      <bpmndi:BPMNEdge id=\"Edge_Flow_6\" bpmnElement=\"Flow_6\">\n        <di:waypoint x=\"1000\" y=\"472\"/>\n        <di:waypoint x=\"1040\" y=\"472\"/>\n        <di:waypoint x=\"1040\" y=\"415\"/>\n        <di:waypoint x=\"1082\" y=\"415\"/>\n      </bpmndi:BPMNEdge>\n    </bpmndi:BPMNPlane>\n  </bpmndi:BPMNDiagram>\n</bpmn:definitions>\n",
  "bpmn_p02": "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<bpmn:definitions xmlns:bpmn=\"http://www.omg.org/spec/BPMN/20100524/MODEL\"\n                  xmlns:bpmndi=\"http://www.omg.org/spec/BPMN/20100524/DI\"\n                  xmlns:dc=\"http://www.omg.org/spec/DD/20100524/DC\"\n                  xmlns:di=\"http://www.omg.org/spec/DD/20100524/DI\"\n                  id=\"Defs_P02_NoteRenseignement_ToBe\"\n                  targetNamespace=\"http://auah.ma/gusi/bpmn\">\n  <bpmn:collaboration id=\"Collab_NR_ToBe\">\n    <bpmn:participant id=\"Part_NR_ToBe\" name=\"AUAH — Processus Note de Renseignement Urbanistique (To-Be Automatisé &lt; 48h)\" processRef=\"Proc_NR_ToBe\"/>\n  </bpmn:collaboration>\n  <bpmn:process id=\"Proc_NR_ToBe\" isExecutable=\"false\">\n    <bpmn:laneSet id=\"LaneSet_NR\">\n      <bpmn:lane id=\"Lane_Citoyen\" name=\"Usager / Architecte / Notaire (Portail E-Services)\">\n        <bpmn:flowNodeRef>Start_NR</bpmn:flowNodeRef>\n        <bpmn:flowNodeRef>End_NR</bpmn:flowNodeRef>\n      </bpmn:lane>\n      <bpmn:lane id=\"Lane_SI\" name=\"Plateforme API / Référentiel Foncier BDU / GED\">\n        <bpmn:flowNodeRef>Task_AuthPay</bpmn:flowNodeRef>\n        <bpmn:flowNodeRef>Task_SpatialQuery</bpmn:flowNodeRef>\n        <bpmn:flowNodeRef>Task_GenPDF</bpmn:flowNodeRef>\n      </bpmn:lane>\n      <bpmn:lane id=\"Lane_Topo\" name=\"Service Topographie (Validation &amp; Signature Loi 43-20)\">\n        <bpmn:flowNodeRef>Task_ValidSign</bpmn:flowNodeRef>\n      </bpmn:lane>\n    </bpmn:laneSet>\n    <bpmn:startEvent id=\"Start_NR\" name=\"Demande NR &amp; localisation parcelle sur WebSIG\">\n      <bpmn:outgoing>FNR_1</bpmn:outgoing>\n    </bpmn:startEvent>\n    <bpmn:serviceTask id=\"Task_AuthPay\" name=\"Authentification SSO &amp; Paiement en ligne (TPE/CMI)\">\n      <bpmn:incoming>FNR_1</bpmn:incoming>\n      <bpmn:outgoing>FNR_2</bpmn:outgoing>\n    </bpmn:serviceTask>\n    <bpmn:serviceTask id=\"Task_SpatialQuery\" name=\"Intersection spatiale automatique BDU Vecteur + Cadastre ANCFCC\">\n      <bpmn:incoming>FNR_2</bpmn:incoming>\n      <bpmn:outgoing>FNR_3</bpmn:outgoing>\n    </bpmn:serviceTask>\n    <bpmn:userTask id=\"Task_ValidSign\" name=\"Contrôle conformité PA/CAUA &amp; Signature électronique (Loi 43-20)\">\n      <bpmn:incoming>FNR_3</bpmn:incoming>\n      <bpmn:outgoing>FNR_4</bpmn:outgoing>\n    </bpmn:userTask>\n    <bpmn:serviceTask id=\"Task_GenPDF\" name=\"Génération PDF sécurisé (QR Code) + Archivage GED (10 ans)\">\n      <bpmn:incoming>FNR_4</bpmn:incoming>\n      <bpmn:outgoing>FNR_5</bpmn:outgoing>\n    </bpmn:serviceTask>\n    <bpmn:endEvent id=\"End_NR\" name=\"Note de Renseignement délivrée en ligne (&lt; 24h)\">\n      <bpmn:incoming>FNR_5</bpmn:incoming>\n    </bpmn:endEvent>\n    <bpmn:sequenceFlow id=\"FNR_1\" sourceRef=\"Start_NR\" targetRef=\"Task_AuthPay\"/>\n    <bpmn:sequenceFlow id=\"FNR_2\" sourceRef=\"Task_AuthPay\" targetRef=\"Task_SpatialQuery\"/>\n    <bpmn:sequenceFlow id=\"FNR_3\" sourceRef=\"Task_SpatialQuery\" targetRef=\"Task_ValidSign\"/>\n    <bpmn:sequenceFlow id=\"FNR_4\" sourceRef=\"Task_ValidSign\" targetRef=\"Task_GenPDF\"/>\n    <bpmn:sequenceFlow id=\"FNR_5\" sourceRef=\"Task_GenPDF\" targetRef=\"End_NR\"/>\n  </bpmn:process>\n  <bpmndi:BPMNDiagram id=\"BPMNDiagram_P02\">\n    <bpmndi:BPMNPlane id=\"BPMNPlane_P02\" bpmnElement=\"Collab_NR_ToBe\">\n      <bpmndi:BPMNShape id=\"Shape_Part_NR\" bpmnElement=\"Part_NR_ToBe\" isHorizontal=\"true\">\n        <dc:Bounds x=\"120\" y=\"60\" width=\"980\" height=\"420\"/>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Lane_Citoyen\" bpmnElement=\"Lane_Citoyen\" isHorizontal=\"true\">\n        <dc:Bounds x=\"150\" y=\"60\" width=\"950\" height=\"130\"/>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Lane_SI\" bpmnElement=\"Lane_SI\" isHorizontal=\"true\">\n        <dc:Bounds x=\"150\" y=\"190\" width=\"950\" height=\"150\"/>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Lane_Topo\" bpmnElement=\"Lane_Topo\" isHorizontal=\"true\">\n        <dc:Bounds x=\"150\" y=\"340\" width=\"950\" height=\"140\"/>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Start_NR\" bpmnElement=\"Start_NR\">\n        <dc:Bounds x=\"212\" y=\"107\" width=\"36\" height=\"36\"/>\n        <bpmndi:BPMNLabel><dc:Bounds x=\"175\" y=\"148\" width=\"110\" height=\"34\"/></bpmndi:BPMNLabel>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Task_AuthPay\" bpmnElement=\"Task_AuthPay\">\n        <dc:Bounds x=\"300\" y=\"225\" width=\"160\" height=\"80\"/>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Task_SpatialQuery\" bpmnElement=\"Task_SpatialQuery\">\n        <dc:Bounds x=\"510\" y=\"225\" width=\"170\" height=\"80\"/>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Task_ValidSign\" bpmnElement=\"Task_ValidSign\">\n        <dc:Bounds x=\"515\" y=\"370\" width=\"165\" height=\"80\"/>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_Task_GenPDF\" bpmnElement=\"Task_GenPDF\">\n        <dc:Bounds x=\"740\" y=\"225\" width=\"170\" height=\"80\"/>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNShape id=\"Shape_End_NR\" bpmnElement=\"End_NR\">\n        <dc:Bounds x=\"982\" y=\"107\" width=\"36\" height=\"36\"/>\n        <bpmndi:BPMNLabel><dc:Bounds x=\"940\" y=\"148\" width=\"120\" height=\"34\"/></bpmndi:BPMNLabel>\n      </bpmndi:BPMNShape>\n      <bpmndi:BPMNEdge id=\"Edge_FNR_1\" bpmnElement=\"FNR_1\">\n        <di:waypoint x=\"248\" y=\"125\"/>\n        <di:waypoint x=\"274\" y=\"125\"/>\n        <di:waypoint x=\"274\" y=\"265\"/>\n        <di:waypoint x=\"300\" y=\"265\"/>\n      </bpmndi:BPMNEdge>\n      <bpmndi:BPMNEdge id=\"Edge_FNR_2\" bpmnElement=\"FNR_2\">\n        <di:waypoint x=\"460\" y=\"265\"/>\n        <di:waypoint x=\"510\" y=\"265\"/>\n      </bpmndi:BPMNEdge>\n      <bpmndi:BPMNEdge id=\"Edge_FNR_3\" bpmnElement=\"FNR_3\">\n        <di:waypoint x=\"595\" y=\"305\"/>\n        <di:waypoint x=\"595\" y=\"370\"/>\n      </bpmndi:BPMNEdge>\n      <bpmndi:BPMNEdge id=\"Edge_FNR_4\" bpmnElement=\"FNR_4\">\n        <di:waypoint x=\"680\" y=\"410\"/>\n        <di:waypoint x=\"825\" y=\"410\"/>\n        <di:waypoint x=\"825\" y=\"305\"/>\n      </bpmndi:BPMNEdge>\n      <bpmndi:BPMNEdge id=\"Edge_FNR_5\" bpmnElement=\"FNR_5\">\n        <di:waypoint x=\"910\" y=\"265\"/>\n        <di:waypoint x=\"945\" y=\"265\"/>\n        <di:waypoint x=\"945\" y=\"125\"/>\n        <di:waypoint x=\"982\" y=\"125\"/>\n      </bpmndi:BPMNEdge>\n    </bpmndi:BPMNPlane>\n  </bpmndi:BPMNDiagram>\n</bpmn:definitions>\n",
  "archimate": {
    "elements": [
      {
        "id": "id-CAP-01",
        "type": "Capability",
        "name": "CAP-01 - Planification urbaine (SDAU, PA, PDAR, PZ)",
        "doc": "Domaine: Planification | Importance: 5/5 | Maturité: 3/5 | Owner: DET / Div. Études"
      },
      {
        "id": "id-CAP-02",
        "type": "Capability",
        "name": "CAP-02 - Gestion foncière, cadastrale & topographique (BDU)",
        "doc": "Domaine: Foncier & SIG | Importance: 5/5 | Maturité: 2/5 | Owner: DET / Div. Foncier & Topo"
      },
      {
        "id": "id-CAP-03",
        "type": "Capability",
        "name": "CAP-03 - Instruction des autorisations (construire, lotir, morceler)",
        "doc": "Domaine: Gestion Urbaine | Importance: 5/5 | Maturité: 2/5 | Owner: DGUR / Div. Gestion Urbaine"
      },
      {
        "id": "id-CAP-04",
        "type": "Capability",
        "name": "CAP-04 - Délivrance des Notes de Renseignements (<48h)",
        "doc": "Domaine: Gestion Urbaine | Importance: 5/5 | Maturité: 3/5 | Owner: DET / Sce Topographie"
      },
      {
        "id": "id-CAP-05",
        "type": "Capability",
        "name": "CAP-05 - Suivi des grands projets & gestion des infractions (Loi 66-12)",
        "doc": "Domaine: Gestion Urbaine | Importance: 4/5 | Maturité: 2/5 | Owner: DGUR / Sce Contrôle"
      },
      {
        "id": "id-CAP-06",
        "type": "Capability",
        "name": "CAP-06 - Relation usagers, e-services & réclamations",
        "doc": "Domaine: Relation Usagers | Importance: 5/5 | Maturité: 2/5 | Owner: Direction / DAAF"
      },
      {
        "id": "id-CAP-07",
        "type": "Capability",
        "name": "CAP-07 - Gestion juridique, réglementaire & contentieux",
        "doc": "Domaine: Juridique | Importance: 4/5 | Maturité: 2/5 | Owner: DGUR / Div. Juridique"
      },
      {
        "id": "id-CAP-08",
        "type": "Capability",
        "name": "CAP-08 - Veille territoriale, BI & pilotage stratégique",
        "doc": "Domaine: Pilotage | Importance: 4/5 | Maturité: 1/5 | Owner: Direction / Chargé Mission"
      },
      {
        "id": "id-CAP-09",
        "type": "Capability",
        "name": "CAP-09 - Fonctions support (RH, Budget, Marchés, GEC, Archives)",
        "doc": "Domaine: Support | Importance: 3/5 | Maturité: 2/5 | Owner: DAAF"
      },
      {
        "id": "id-CAP-10",
        "type": "Capability",
        "name": "CAP-10 - Sécurité, conformité (09-08/05-20) & continuité SI",
        "doc": "Domaine: Socle SI | Importance: 5/5 | Maturité: 1/5 | Owner: Service IT / RSSI"
      },
      {
        "id": "id-PROC-01",
        "type": "BusinessProcess",
        "name": "P01 - Instruction des autorisations d'urbanisme",
        "doc": ""
      },
      {
        "id": "id-PROC-02",
        "type": "BusinessProcess",
        "name": "P02 - Délivrance Note de Renseignements (<48h)",
        "doc": ""
      },
      {
        "id": "id-PROC-03",
        "type": "BusinessProcess",
        "name": "P03 - Planification urbaine (PA, SDAU, PDAR, PZ)",
        "doc": ""
      },
      {
        "id": "id-PROC-04",
        "type": "BusinessProcess",
        "name": "P04 - Gestion foncière, cadastrale & topographique",
        "doc": ""
      },
      {
        "id": "id-PROC-05",
        "type": "BusinessProcess",
        "name": "P05 - Suivi grands projets & infractions (Loi 66-12)",
        "doc": ""
      },
      {
        "id": "id-PROC-06",
        "type": "BusinessProcess",
        "name": "P06 - Gestion des réclamations & relation usagers",
        "doc": ""
      },
      {
        "id": "id-PROC-07",
        "type": "BusinessProcess",
        "name": "P07 - Support administratif, budget, marchés & RH",
        "doc": ""
      },
      {
        "id": "id-APP-01",
        "type": "ApplicationComponent",
        "name": "URB_Instruction_Rokhas (ROKHAS (rokhas.ma))",
        "doc": "TIME: Investir | 6R: Conserver | Valeur: 5/5 | Qualité: 3/5 | Coût: 0 kMAD/an | Zone POS: Zone Échange"
      },
      {
        "id": "id-APP-02",
        "type": "ApplicationComponent",
        "name": "SIG_BDU_ArcGIS (ArcGIS Enterprise / Desktop + PostGIS (BDU))",
        "doc": "TIME: Investir | 6R: Replateformer | Valeur: 5/5 | Qualité: 3/5 | Coût: 320 kMAD/an | Zone POS: Zone Référentiel"
      },
      {
        "id": "id-APP-03",
        "type": "ApplicationComponent",
        "name": "SIG_DAO_AutoCAD (AutoCAD / AutoCAD Map 3D)",
        "doc": "TIME: Investir | 6R: Conserver | Valeur: 4/5 | Qualité: 3/5 | Coût: 110 kMAD/an | Zone POS: Zone Opération"
      },
      {
        "id": "id-APP-04",
        "type": "ApplicationComponent",
        "name": "EXG_Portail_AUAH (Portail Web & E-Services AUAH (auah.ma))",
        "doc": "TIME: Migrer | 6R: Refondre | Valeur: 5/5 | Qualité: 2/5 | Coût: 140 kMAD/an | Zone POS: Zone Échange"
      },
      {
        "id": "id-APP-05",
        "type": "ApplicationComponent",
        "name": "URB_NoteRens_ENote (Module E-Note & Géoportail Local)",
        "doc": "TIME: Migrer | 6R: Refondre | Valeur: 5/5 | Qualité: 2/5 | Coût: 90 kMAD/an | Zone POS: Zone Opération"
      },
      {
        "id": "id-APP-06",
        "type": "ApplicationComponent",
        "name": "URB_Suivi_Interne (SI Métier Interne AUAH (Suivi dossiers, Études, Infractions, Facturation))",
        "doc": "TIME: Migrer | 6R: Racheter | Valeur: 5/5 | Qualité: 2/5 | Coût: 260 kMAD/an | Zone POS: Zone Opération"
      },
      {
        "id": "id-APP-07",
        "type": "ApplicationComponent",
        "name": "EXG_Geoportail_Taamir (TAAMIR (taamir.gov.ma))",
        "doc": "TIME: Migrer | 6R: Conserver | Valeur: 4/5 | Qualité: 2/5 | Coût: 0 kMAD/an | Zone POS: Zone Échange"
      },
      {
        "id": "id-APP-08",
        "type": "ApplicationComponent",
        "name": "EXG_Reclamation_Chikaya (CHIKAYA (chikaya.ma))",
        "doc": "TIME: Tolérer | 6R: Conserver | Valeur: 3/5 | Qualité: 3/5 | Coût: 0 kMAD/an | Zone POS: Zone Échange"
      },
      {
        "id": "id-APP-09",
        "type": "ApplicationComponent",
        "name": "SUP_Courrier_GEC (Bureau d'Ordre Électronique / GEC)",
        "doc": "TIME: Investir | 6R: Replateformer | Valeur: 4/5 | Qualité: 3/5 | Coût: 85 kMAD/an | Zone POS: Zone Ressources"
      },
      {
        "id": "id-APP-10",
        "type": "ApplicationComponent",
        "name": "SUP_Archives_GED (Archivage Électronique & Dossiers Numérisés)",
        "doc": "TIME: Migrer | 6R: Racheter | Valeur: 4/5 | Qualité: 1/5 | Coût: 70 kMAD/an | Zone POS: Zone Ressources"
      },
      {
        "id": "id-APP-11",
        "type": "ApplicationComponent",
        "name": "SUP_Finance_Compta (Gestion Budgétaire, Comptable & Marchés)",
        "doc": "TIME: Migrer | 6R: Racheter | Valeur: 4/5 | Qualité: 2/5 | Coût: 180 kMAD/an | Zone POS: Zone Ressources"
      },
      {
        "id": "id-APP-12",
        "type": "ApplicationComponent",
        "name": "SUP_RH_Paie (Gestion RH & Paie (50 agents))",
        "doc": "TIME: Éliminer | 6R: Racheter | Valeur: 3/5 | Qualité: 2/5 | Coût: 95 kMAD/an | Zone POS: Zone Ressources"
      },
      {
        "id": "id-APP-13",
        "type": "ApplicationComponent",
        "name": "SUP_Messagerie_Collab (Messagerie & Outils Collaboratifs)",
        "doc": "TIME: Éliminer | 6R: Racheter | Valeur: 3/5 | Qualité: 2/5 | Coût: 65 kMAD/an | Zone POS: Zone Ressources"
      },
      {
        "id": "id-APP-14",
        "type": "ApplicationComponent",
        "name": "URB_Shadow_Bureautique (Outils Bureautiques & Registres Manuels (Excel / Registres papier))",
        "doc": "TIME: Éliminer | 6R: Retirer | Valeur: 2/5 | Qualité: 1/5 | Coût: 45 kMAD/an | Zone POS: Retiré (Éliminé)"
      },
      {
        "id": "id-TOBE-ESB",
        "type": "ApplicationComponent",
        "name": "SOC_Integration_APIGW_ESB (Plateforme API & Bus d'échanges)",
        "doc": "Brique structurante de l'architecture cible To-Be"
      },
      {
        "id": "id-TOBE-IAM",
        "type": "ApplicationComponent",
        "name": "SOC_Securite_IAM_SSO (Keycloak / MFA / Annuaire unifié)",
        "doc": "Brique structurante de l'architecture cible To-Be"
      },
      {
        "id": "id-TOBE-MDM",
        "type": "ApplicationComponent",
        "name": "SIG_RefFoncier_BDU_Vecteur (Référentiel Foncier & Parcellaire Unique)",
        "doc": "Brique structurante de l'architecture cible To-Be"
      },
      {
        "id": "id-TOBE-GED",
        "type": "ApplicationComponent",
        "name": "SUP_GED_SAE_Parapheur (GED Normée & Signature Loi 43-20)",
        "doc": "Brique structurante de l'architecture cible To-Be"
      },
      {
        "id": "id-TOBE-BI",
        "type": "ApplicationComponent",
        "name": "DEC_VeilleUrbaine_DWH_BI (Entrepôt de Données & Tableaux de Bord)",
        "doc": "Brique structurante de l'architecture cible To-Be"
      },
      {
        "id": "id-DATA-01",
        "type": "DataObject",
        "name": "Dossier d'autorisation (ROKHAS / Instruction)",
        "doc": ""
      },
      {
        "id": "id-DATA-02",
        "type": "DataObject",
        "name": "Parcelle & Titre Foncier (Lambert Maroc / ANCFCC)",
        "doc": ""
      },
      {
        "id": "id-DATA-03",
        "type": "DataObject",
        "name": "Document d'Urbanisme (PA, SDAU, CAUA Vecteur)",
        "doc": ""
      },
      {
        "id": "id-DATA-04",
        "type": "DataObject",
        "name": "Note de Renseignement Urbanistique (PDF signé)",
        "doc": ""
      },
      {
        "id": "id-DATA-05",
        "type": "DataObject",
        "name": "Données Usagers & Identités (Loi 09-08 CNDP)",
        "doc": ""
      },
      {
        "id": "id-TECH-01",
        "type": "Node",
        "name": "As-Is : Serveurs On-Premise AUAH (Salle non normée)",
        "doc": ""
      },
      {
        "id": "id-TECH-02",
        "type": "Node",
        "name": "To-Be : Cloud Souverain Mutualisé MATNUHPV (Conforme DGSSI Loi 05-20)",
        "doc": ""
      },
      {
        "id": "id-TECH-03",
        "type": "Node",
        "name": "To-Be : Site PRA & Sauvegarde Externalisée (RTO <= 4h, RPO <= 1h)",
        "doc": ""
      }
    ],
    "relationships": [
      {
        "id": "id-rel-001",
        "type": "Flow",
        "source": "id-APP-01",
        "target": "id-APP-06",
        "name": "F01: Dossiers d'instruction & avis [MANUEL]"
      },
      {
        "id": "id-rel-002",
        "type": "Flow",
        "source": "id-APP-01",
        "target": "id-APP-02",
        "name": "F02: Localisation / emprise projets autorisés [MANUEL]"
      },
      {
        "id": "id-rel-003",
        "type": "Flow",
        "source": "id-APP-03",
        "target": "id-APP-02",
        "name": "F03: Plans topo & PA (DWG -> SHP) [FICHIER]"
      },
      {
        "id": "id-rel-004",
        "type": "Flow",
        "source": "id-APP-02",
        "target": "id-APP-05",
        "name": "F04: Couches PA / Zonage pour NR [SEMI-AUTO]"
      },
      {
        "id": "id-rel-005",
        "type": "Flow",
        "source": "id-APP-04",
        "target": "id-APP-05",
        "name": "F05: Demandes de Note de Renseignement [AUTO]"
      },
      {
        "id": "id-rel-006",
        "type": "Flow",
        "source": "id-APP-04",
        "target": "id-APP-06",
        "name": "F06: Paiements CB & pré-instructions [FICHIER]"
      },
      {
        "id": "id-rel-007",
        "type": "Flow",
        "source": "id-APP-02",
        "target": "id-APP-07",
        "name": "F07: Plans d'Aménagement homologués [FICHIER]"
      },
      {
        "id": "id-rel-008",
        "type": "Flow",
        "source": "id-APP-08",
        "target": "id-APP-14",
        "name": "F08: Réclamations citoyennes [MANUEL]"
      },
      {
        "id": "id-rel-009",
        "type": "Flow",
        "source": "id-APP-06",
        "target": "id-APP-11",
        "name": "F09: États de facturation / redevances [MANUEL]"
      },
      {
        "id": "id-rel-010",
        "type": "Flow",
        "source": "id-APP-06",
        "target": "id-APP-14",
        "name": "F10: Indicateurs et statistiques tutelle [MANUEL]"
      },
      {
        "id": "id-rel-011",
        "type": "Flow",
        "source": "id-APP-09",
        "target": "id-APP-10",
        "name": "F11: Courriers & autorisations à archiver [MANUEL]"
      },
      {
        "id": "id-rel-012",
        "type": "Flow",
        "source": "id-APP-12",
        "target": "id-APP-11",
        "name": "F12: Écritures de paie (50 agents) [FICHIER]"
      },
      {
        "id": "id-rel-013",
        "type": "Serving",
        "source": "id-TOBE-ESB",
        "target": "id-APP-01",
        "name": "Interface API REST sécurisée (To-Be)"
      },
      {
        "id": "id-rel-014",
        "type": "Serving",
        "source": "id-TOBE-ESB",
        "target": "id-APP-02",
        "name": "Interface API REST sécurisée (To-Be)"
      },
      {
        "id": "id-rel-015",
        "type": "Serving",
        "source": "id-TOBE-ESB",
        "target": "id-APP-04",
        "name": "Interface API REST sécurisée (To-Be)"
      },
      {
        "id": "id-rel-016",
        "type": "Serving",
        "source": "id-TOBE-ESB",
        "target": "id-APP-07",
        "name": "Interface API REST sécurisée (To-Be)"
      },
      {
        "id": "id-rel-017",
        "type": "Serving",
        "source": "id-TOBE-ESB",
        "target": "id-APP-08",
        "name": "Interface API REST sécurisée (To-Be)"
      },
      {
        "id": "id-rel-018",
        "type": "Serving",
        "source": "id-TOBE-ESB",
        "target": "id-TOBE-MDM",
        "name": "Interface API REST sécurisée (To-Be)"
      },
      {
        "id": "id-rel-019",
        "type": "Serving",
        "source": "id-TOBE-ESB",
        "target": "id-TOBE-GED",
        "name": "Interface API REST sécurisée (To-Be)"
      },
      {
        "id": "id-rel-020",
        "type": "Serving",
        "source": "id-TOBE-ESB",
        "target": "id-TOBE-BI",
        "name": "Interface API REST sécurisée (To-Be)"
      }
    ]
  }
};
