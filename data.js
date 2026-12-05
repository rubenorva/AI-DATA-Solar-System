/* ==========================================================================
   Estructura del organigrama AI&DATA PY27 (fuente: CR_mapping.pdf).
   - Solo define POSICIONES y el nombre que aparece en el PDF.
   - Las personas reales vienen del Excel. Si el nombre no existe en el Excel,
     la posición se muestra como "Por asignar" y la persona no aparece.
   - ORG_ALIAS: nombre del PDF -> nombre en el Excel, cuando no coinciden tal cual.
   ========================================================================== */
window.ORG_STRUCTURE = {
  t: "AI&Data Offering Lead", c: "AL", p: "Ivan Velazco", tone: "offering", ch: [

    { t: "MOL AI & Insights", c: "MI", p: "Luis Martinez", tone: "mol", ch: [
      { t: "Tech Growth Leader · AWS", c: "TA", p: "Ricardo Haro", tone: "tgl", ch: [
        { t: "KL · AWS", c: "KA", p: "Tanushree Dutta", tone: "kl" },
        { t: "Talent Coordinator · AWS", c: "TA", p: "Evian Jose Alexis Inclan Laureano", tone: "coord" }
      ]},
      { t: "Tech Growth Leader · Databricks", c: "TD", p: "Somnath Deshmukh", tone: "tgl", ch: [
        { t: "KL · Databricks", c: "KD", p: "Shriram Balaji Govindasamy Rajagopalan", tone: "kl" },
        { t: "Talent Coordinator · Databricks", c: "TD", p: "Himanshu Kumar", tone: "coord" },
        { t: "Projects Coordinator · Databricks", c: "PD", p: "Martin Rodrigo Martinez Rodriguez", tone: "coord" }
      ]},
      { t: "Tech Growth Leader · GCP", c: "TG", p: "Edgardo Martinez", tone: "tgl", ch: [
        { t: "KL · GCP", c: "KG", p: "Nishank Pareek", tone: "kl" },
        { t: "Projects Coordinator · GCP", c: "PG", p: "Sergio Arturo Moreno Almirudis", tone: "coord" },
        { t: "Talent Coordinator · GCP", c: "TG", p: "Raul Alonso Villarreal Rangel", tone: "coord" }
      ]},
      { t: "AI-CAI Manager", c: "AM", p: "Daniel Grimaldo", tone: "tgl", ch: [
        { t: "KL · Agentic AI", c: "KA", p: "Hector Duran", tone: "kl" },
        { t: "KL · PAI/CAI", c: "KP", p: "Eleazar Martinez", tone: "kl" },
        { t: "KL · Deloitte AI tools", c: "KT", p: "Felipe Gutierrez", tone: "kl" },
        { t: "KL · Cloud Analytics Python", c: "KP", p: "Kamlesh Gupta", tone: "kl" }
      ]}
    ]},

    { t: "MOL Data Engineering & Analytics", c: "MA", p: "Julio Ramirez", tone: "mol", ch: [
      { t: "Operate Data Quality Coordinator", c: "OC", p: "Jorge Granados Ortiz", tone: "coord" },
      { t: "Growth & Development Operate", c: "GO", p: "Carlos Nakid Gil", tone: "coord" },
      { t: "SQL Manager", c: "SM", p: "Surya Rajendra", tone: "tgl", ch: [
        { t: "SQL Initiative Coordinator", c: "SC", p: "Prashant Nilayam", tone: "coord" },
        { t: "SQL Initiative Coordinator", c: "SC", p: "Adhithya Ramados", tone: "coord" },
        { t: "KL · SQL", c: "KS", p: "Leonardo Amaretto", tone: "kl" }
      ]},
      { t: "Tech Growth Leader · Snowflake", c: "TS", p: "Elias Hernandez", tone: "tgl", ch: [
        { t: "Projects Coordinator · Snowflake", c: "PS", p: "Alonso Zepeda Echavarria", tone: "coord" },
        { t: "Talent Coordinator · Snowflake", c: "TS", p: "Alberto Macias Alcibar", tone: "coord" },
        { t: "KL · Snowflake", c: "KS", p: "Ramon Alejandro Reza Erivez", tone: "kl" }
      ]},
      { t: "Tech Growth Leader · Informatica", c: "TI", p: "Shashi Ranjan", tone: "tgl", ch: [
        { t: "Talent Coordinator · Informatica", c: "TI", p: "David Eduardo Castanedo Varela", tone: "coord" },
        { t: "Projects Coordinator · Informatica", c: "PI", p: "Rosa Elena Ayala Fuentes", tone: "coord" },
        { t: "KL · Informatica", c: "KI", p: "Erick Carmona Jimenez", tone: "kl" }
      ]}
    ]},

    { t: "MOL Data Ops", c: "MO", p: "Guillermo Hernandez", tone: "mol", ch: [
      { t: "Tech Growth Leader · Oracle", c: "TO", p: "Omar Sanchez", tone: "tgl", ch: [
        { t: "KL · Oracle AIDP", c: "KA", p: "Fernando Anaya Villalvazo", tone: "kl" },
        { t: "KL · Oracle FAW", c: "KF", p: "Canseco Victor Manuel Hernandez Diez", tone: "kl" },
        { t: "KL · Oracle ODI", c: "KO", p: "Saadid Ali Martin Rubio Placeres", tone: "kl" },
        { t: "Projects Coordinator · Oracle", c: "PO", p: "Frida Martinez Flores", tone: "coord" },
        { t: "Talent Coordinator · Oracle", c: "TO", p: "Erick Barragan Gamboa", tone: "coord" }
      ]},
      { t: "Tech Growth Leader · Azure", c: "TA", p: "Jorge Aguilera", tone: "tgl", ch: [
        { t: "KL · Cloud Analytics Azure", c: "KA", p: "Adrian Avila Olmos", tone: "kl" },
        { t: "Projects Coordinator · Azure", c: "PA", p: "Daira Yunuen Vergara Celis", tone: "coord" },
        { t: "Talent Coordinator · Azure", c: "TA", p: "Tamara Hernandez Alvarado", tone: "coord" }
      ]},
      { t: "Data Viz Manager", c: "DM", p: "Jorge Aguilera", tone: "tgl", ch: [
        { t: "KL · PBI", c: "KP", tone: "kl" },
        { t: "KL · Tableau", c: "KT", p: "Gabriel Castellanos Morales", tone: "kl" },
        { t: "KL · Looker Data Studio", c: "KS", p: "Daniela Carreon Roiz", tone: "kl" }
      ]},
      { t: "Business Support Lead", c: "BL", p: "Erick Gerardo Chavarria Gonzalez", tone: "tgl", ch: [
        { t: "Business Support Champion", c: "BC", p: "Laura Patricia Garcia Tiscareno", tone: "champion" }
      ]}
    ]},

    { t: "Business Data Leader", c: "BL", p: "Marco Pina", tone: "enabler", ch: [
      { t: "Business Data Coordinator", c: "BC", p: "Gamariel Lopez Izizaga", tone: "coord" }
    ]},

    { t: "Integration & Connection Leader", c: "IL", p: "Alejandra Pina", tone: "enabler", ch: [
      { t: "Hybrid Model Champion", c: "HC", p: "Oscar Munoz Sanchez", tone: "champion", ch: [
        { t: "Hybrid Model Coordinator", c: "HC", p: "Luis David Cardenas Cisneros", tone: "coord" },
        { t: "Hybrid Model Coordinator", c: "HC", p: "Javier Adolfo Pacheco Sanchez", tone: "coord" },
        { t: "Hybrid Model Coordinator", c: "HC", p: "Luis Andres Arreola Gonzalez", tone: "coord" }
      ]},
      { t: "Newsletter Champion", c: "NC", p: "Damaris Flores Albores", tone: "champion" },
      { t: "On-boarding Champion", c: "OC", p: "Damaris Flores Albores", tone: "champion", ch: [
        { t: "On-boarding Coordinator", c: "OC", p: "Rafael Hernandez Martinez", tone: "coord" },
        { t: "On-boarding Coordinator", c: "OC", p: "Santiago Alvarez Valdivia", tone: "coord" }
      ]}
    ]},

    { t: "Demand & Supply Leader", c: "DL", p: "Anaid Garcia", tone: "enabler", ch: [
      { t: "Bench Champion", c: "BC", p: "Tamara Montserrat Diaz Gomez", tone: "champion" },
      { t: "Finance Leader", c: "FL", p: "Judy Esperanza Montero Zapata", tone: "lead", ch: [
        { t: "Finance Coordinator", c: "FC", p: "Luis Andres Arreola Gonzalez", tone: "coord" }
      ]}
    ]},

    { t: "Capability & Skill Leader", c: "CL", p: "Anahi Jimenez", tone: "enabler", ch: [
      { t: "Growth & Development Champion", c: "GC", p: "Alejandra Hernandez Jaramillo", tone: "champion", ch: [
        { t: "Growth & Development Coordinator", c: "GC", p: "Cruz Diaz Fernando Sebastian", tone: "coord" },
        { t: "Growth & Development Coordinator", c: "GC", p: "Delgado Salcido Brenda Alicia", tone: "coord" },
        { t: "Growth & Development Coordinator", c: "GC", p: "Solis Rodriguez Alberto", tone: "coord" },
        { t: "Growth & Development Coordinator", c: "GC", p: "Rodriguez Banda Kevin Aaron", tone: "coord" }
      ]},
      { t: "Contribution Roles Champion", c: "CC", p: "Diego Coglievina Diaz", tone: "champion", ch: [
        { t: "Contribution Roles Coordinator", c: "CC", p: "Carolina Arciga Lara", tone: "coord" },
        { t: "Contribution Roles Coordinator", c: "CC", p: "Mario Alberto Gonzalez Valdez", tone: "coord" },
        { t: "Contribution Roles Coordinator", c: "CC", p: "Oscar Lopez Acevedo", tone: "coord" },
        { t: "KEI Champion", c: "KC", p: "Angel Ruben Ortega Vazquez", tone: "champion", ch: [
          { t: "KEI Coordinator", c: "KC", p: "Araceli Paola Malagon Sanchez", tone: "coord" }
        ]}
      ]}
    ]},

    { t: "People Experience Leader", c: "PL", p: "Ix-chel Cabanas", tone: "enabler", ch: [
      { t: "People & Experience Champion", c: "PC", p: "Angel Ruben Ortega Vazquez", tone: "champion", ch: [
        { t: "People & Experience Coordinator", c: "PC", p: "Cristian Gonzalez Ramirez", tone: "coord" },
        { t: "People & Experience Coordinator", c: "PC", p: "Alexis Uribe Trujillo", tone: "coord" },
        { t: "People & Experience Coordinator", c: "PC", p: "Carolina Martin Guzman", tone: "coord" },
        { t: "People & Experience Coordinator", c: "PC", p: "Felipe Manuel Esucdero Juarez", tone: "coord" },
        { t: "People & Experience Coordinator", c: "PC", p: "Mariana Moreno Martinez", tone: "coord" },
        { t: "People & Experience Coordinator", c: "PC", p: "Paola Jacqueline Morales Santamaria", tone: "coord" }
      ]},
      { t: "Trainees Champion", c: "TC", p: "Gamariel Lopez Izizaga", tone: "champion" },
      { t: "Catch Up · Interaction Champion", c: "CC", p: "Carolina Lucas Dophe", tone: "champion", ch: [
        { t: "Interaction Coordinator", c: "IC", p: "Emmanuel Jimenez Soriano", tone: "coord" }
      ]},
      { t: "PX & Hybrid Model Champion · Guadalajara", c: "PG", p: "Ernesto Ulises Romero Delgado", tone: "champion", ch: [
        { t: "PX & Hybrid Model Coordinator · Guadalajara", c: "PG", p: "Miguel Angel Santillan Ochoa", tone: "coord" },
        { t: "PX & Hybrid Model Coordinator · Guadalajara", c: "PG", p: "Tomas Aguilar Rodriguez", tone: "coord" }
      ]},
      { t: "PX Champion · CD / Edo MX", c: "P", p: "Aide Paola Rios Rivero", tone: "champion", ch: [
        { t: "PX Coordinator · CD / Edo MX", c: "P", p: "Pablo Eduardo Lopez Alonso", tone: "coord" },
        { t: "PX Coordinator · CD / Edo MX", c: "P", p: "Arturo David Gutierrez Juarez", tone: "coord" }
      ]}
    ]}
  ]
};

/* Alias: nombre en el PDF -> nombre del mismo trabajador en el Excel (cuando difieren). */
window.ORG_ALIAS = {
 "Ivan Velazco": "VELAZCO CASTILLO RODOLFO IVAN",
 "Ricardo Haro": "RAMIREZ HARO RICARDO",
 "Tanushree Dutta": "DUTTA TANUSHREE",
 "Evian Jose Alexis Inclan Laureano": "INCLAN LAUREANO EVIAN JOSE ALEXIS",
 "Somnath Deshmukh": "DESHMUKH SOMNATH",
 "Shriram Balaji Govindasamy Rajagopalan": "GOVINDASAMY RAJAGOPALAN SHRIRAM BALAJI",
 "Himanshu Kumar": "HIMANSHU KUMAR",
 "Martin Rodrigo Martinez Rodriguez": "MARTINEZ RODRIGUEZ MARTIN RODRIGO",
 "Edgardo Martinez": "MARTINEZ LUNA EDGARDO",
 "Nishank Pareek": "PAREEK NISHANK",
 "Sergio Arturo Moreno Almirudis": "MORENO ALMIRUDIS SERGIO ARTURO",
 "Raul Alonso Villarreal Rangel": "VILLARREAL RANGEL RAUL ALONSO",
 "Daniel Grimaldo": "GRIMALDO GARCIA JOSE DANIEL",
 "Hector Duran": "DURAN LOPEZ VELARDE HECTOR",
 "Eleazar Martinez": "MARTINEZ MARTINEZ ELEAZAR",
 "Felipe Gutierrez": "GUTIERREZ DE ANDA FELIPE DE JESUS",
 "Kamlesh Gupta": "GUPTA KAMLESH",
 "Julio Ramirez": "RAMIREZ VEGA JULIO EDUARDO",
 "Jorge Granados Ortiz": "GRANADOS ORTIZ JORGE",
 "Carlos Nakid Gil": "NAKID GIL CARLOS",
 "Surya Rajendra": "RAJENDRAN SURYA PRAKASH",
 "Prashant Nilayam": "PRASHANT NILAYAM",
 "Adhithya Ramados": "RAMADOSS ADHITHYA",
 "Leonardo Amaretto": "ESPINOSA JIMENEZ LEONARDO AMARETTO",
 "Elias Hernandez": "HERNANDEZ CASAS ELIAS",
 "Alonso Zepeda Echavarria": "ECHAVARRIA ZEPEDA ALONSO",
 "Alberto Macias Alcibar": "MACIAS ALCIBAR ALBERTO",
 "Ramon Alejandro Reza Erivez": "REZA ERIVES RAMON ALEJANDRO",
 "Shashi Ranjan": "SHASHI RANJAN",
 "David Eduardo Castanedo Varela": "CASTANEDO VARELA DAVID EDUARDO",
 "Rosa Elena Ayala Fuentes": "AYALA FUENTES ROSA ELENA",
 "Erick Carmona Jimenez": "CARMONA JIMENEZ ERICK",
 "Guillermo Hernandez": "HERNANDEZ ORTEGA GUILLERMO",
 "Omar Sanchez": "SANCHEZ ALFARO OMAR",
 "Fernando Anaya Villalvazo": "ANAYA VILLALVAZO FERNANDO",
 "Canseco Victor Manuel Hernandez Diez": "HERNANDEZ DIEZ CANSECO VICTOR MANUEL",
 "Saadid Ali Martin Rubio Placeres": "RUBIO PLACERES SAADID ALI MARTIN",
 "Frida Martinez Flores": "MARTINEZ FLORES FRIDA",
 "Erick Barragan Gamboa": "BARRAGAN GAMBOA ERICK",
 "Jorge Aguilera": "AGUILERA TORREGROSA JORGE LUIS",
 "Adrian Avila Olmos": "AVILA OLMOS ADRIAN",
 "Daira Yunuen Vergara Celis": "VERGARA CELIS DAIRA YUNUEN",
 "Tamara Hernandez Alvarado": "HERNANDEZ ALVARADO TAMARA",
 "Gabriel Castellanos Morales": "CASTELLANOS MORALES GABRIEL",
 "Daniela Carreon Roiz": "CARREON ROIZ DANIELA",
 "Erick Gerardo Chavarria Gonzalez": "CHAVARRIA GONZALEZ ERICK GERARDO",
 "Laura Patricia Garcia Tiscareno": "GARCIA TISCAREÑO LAURA PATRICIA",
 "Marco Pina": "PIÑA BERNAL MARCO ANTONIO",
 "Gamariel Lopez Izizaga": "LOPEZ IZAZAGA GAMARIEL",
 "Alejandra Pina": "PIÑA MORALES ROSARIO ALEJANDRA",
 "Oscar Munoz Sanchez": "MUNOZ SANCHEZ OSCAR",
 "Luis David Cardenas Cisneros": "CARDENAS CISNEROS LUIS DAVID",
 "Javier Adolfo Pacheco Sanchez": "PACHECO SANCHEZ JAVIER ADOLFO",
 "Luis Andres Arreola Gonzalez": "ARREOLA GONZÁLEZ LUIS ANDRES",
 "Damaris Flores Albores": "FLORES ALBORES DAMARIS",
 "Rafael Hernandez Martinez": "HERNANDEZ MARTINEZ RAFAEL",
 "Santiago Alvarez Valdivia": "ALVAREZ VALDIVIA SANTIAGO",
 "Anaid Garcia": "GARCIA HURTADO ANAID JIMENA",
 "Tamara Montserrat Diaz Gomez": "DIAZ GOMEZ TAMARA MONTSERRAT",
 "Judy Esperanza Montero Zapata": "MONTERO ZAPATA JUDY ESPERANZA",
 "Anahi Jimenez": "JIMENEZ ZENDEJAS ANAHI",
 "Alejandra Hernandez Jaramillo": "HERNANDEZ JARAMILLO ALEJANDRA",
 "Cruz Diaz Fernando Sebastian": "CRUZ DÍAZ FERNANDO SEBASTIÁN",
 "Delgado Salcido Brenda Alicia": "DELGADO SALCIDO BRENDA ALICIA",
 "Solis Rodriguez Alberto": "SOLIS RODRIGUEZ ALBERTO",
 "Rodriguez Banda Kevin Aaron": "RODRIGUEZ BANDA KEVIN AARON",
 "Diego Coglievina Diaz": "COGLIEVINA DIAZ DIEGO",
 "Carolina Arciga Lara": "ARCIGA LARA CAROLINA",
 "Mario Alberto Gonzalez Valdez": "GONZALEZ VALDEZ MARIO ALBERTO",
 "Oscar Lopez Acevedo": "LOPEZ ACEVEDO OSCAR",
 "Angel Ruben Ortega Vazquez": "ORTEGA VAZQUEZ ANGEL RUBEN",
 "Araceli Paola Malagon Sanchez": "MALAGON SANCHEZ ARACELI PAOLA",
 "Ix-chel Cabanas": "CABANAS ALBARRAN MARIA IXCHEL",
 "Cristian Gonzalez Ramirez": "GONZALEZ RAMIREZ CRISTIAN",
 "Alexis Uribe Trujillo": "URIBE TRUJILLO ALEXIS",
 "Carolina Martin Guzman": "MARTIN GUZMAN CAROLINA",
 "Felipe Manuel Esucdero Juarez": "ESCUDERO JUAREZ FELIPE MANUEL",
 "Mariana Moreno Martinez": "MORENO MARTÍNEZ MARIANA",
 "Paola Jacqueline Morales Santamaria": "MORALES SANTAMARIA PAOLA JACQUELINE",
 "Carolina Lucas Dophe": "LUCAS DOPHE CAROLINA",
 "Emmanuel Jimenez Soriano": "JIMENEZ SORIANO EMMANUEL",
 "Ernesto Ulises Romero Delgado": "ROMERO DELGADO ERNESTO ULISES",
 "Miguel Angel Santillan Ochoa": "SANTILLAN OCHOA MIGUEL ANGEL",
 "Tomas Aguilar Rodriguez": "AGUILAR RODRIGUEZ TOMAS",
 "Aide Paola Rios Rivero": "RIOS RIVERO AIDE PAOLA",
 "Pablo Eduardo Lopez Alonso": "LOPEZ ALONSO PABLO EDUARDO",
 "Arturo David Gutierrez Juarez": "GUTIERREZ JUAREZ ARTURO DAVID"
};

// Comet: an honorary mention who passes by now and then. Taken from the reference
// solar-system page. Not in the Excel or the PDF org chart, so never counted in KPIs.
// Set to null to hide the comet.
window.SOLAR_COMET = {
  name: "Pamela Esquivel",
  badge: "COSMIC HONORARY MENTION",
  role: "S&A Founder • The Origin of the AI&E Portfolio",
  note: "Honorary mention. Not in the Excel roster, so not counted in the KPIs.",
  quote: "In the earliest days of this technological cosmos, Pamela founded and nurtured the S&A constellation — the stellar seed that, through visionary leadership, dedication, and brilliance, evolved and blossomed into our current AI&E portfolio.",
  journeyTitle: "A New Galactic Journey:",
  journey: "Today, her brilliant trajectory journeys beyond our local boundaries; her radiant light now illuminates a new solar system known as Human Capital, where she continues to inspire and lead with her talent.",
  closing: "The entire AI & DATA crew holds an enduring, heartfelt memory of her voyage, honoring her legacy as a guiding comet whose inspiration forever graces our skies."
};
