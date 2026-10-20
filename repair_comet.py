with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

start_marker = '    // 6. 3D Billboard Sprite Label (Travels natively with the comet at 60fps)'
end_marker = '  triggerComet() {'

start_idx = text.find(start_marker)
end_idx = text.find(end_marker)

if start_idx == -1 or end_idx == -1:
    print('ERROR: markers not found')
    exit(1)

clean_replacement = '''    // 6. 3D Billboard Sprite Label (Travels natively with the comet at 60fps)
    this.cometLabelSprite = this.createComet3DLabel();
    this.cometGroup.add(this.cometLabelSprite);

    this.scene.add(this.cometGroup);
    this.cometGroup.visible = false;

    // Register comet in celestialObjects registry
    const cometRef = {
      id: this.cometData.id,
      mesh: this.cometGroup,
      nodeData: this.cometData,
      type: "comet",
      parentObj: null,
      orbitRadius: 0,
      orbitSpeed: 0,
      angle: 0,
      worldPos: new THREE.Vector3()
    };
    this.celestialObjects.push(cometRef);
    nucleusMesh.userData = cometRef;
    this.cometGroup.userData = cometRef;

    // Flight animation state
    this.cometState = {
      active: false,
      progress: 0,
      duration: 12,
      nextPassTimer: 18,
      startPos: new THREE.Vector3(-680, 220, -580),
      midPos: new THREE.Vector3(60, 40, -50),
      endPos: new THREE.Vector3(750, -180, 680)
    };
  }

  // ==========================================
  // ASTEROID BELT (118 PRACTITIONERS SIN ROL)
  // ==========================================
  createAsteroidBelt() {
    const withoutRoleList = window.MASTER_WITHOUT_ROLE || [];
    if (withoutRoleList.length === 0) return;

    this.asteroidGroup = new THREE.Group();
    this.scene.add(this.asteroidGroup);

    const asteroidCount = withoutRoleList.length;
    // Anillo de asteroides ubicado después de los planetas principales (Radio 360 a 480)
    const beltInnerR = 370;
    const beltOuterR = 500;

    // Crear textura de partícula para asteroides
    const astTexture = this.createNoiseTexture("#71717a", "#d4d4d8", "planet");

    withoutRoleList.forEach((person, idx) => {
      // Posición orbital en el cinturón
      const angle = (idx / asteroidCount) * Math.PI * 2 + (Math.random() - 0.5) * 0.15;
      const distance = beltInnerR + Math.random() * (beltOuterR - beltInnerR);
      const yOffset = (Math.random() - 0.5) * 45; // dispersión vertical 3D

      // Tamaño de roca espacial irregular
      const astSize = 1.6 + Math.random() * 2.2;
      const astGeo = new THREE.DodecahedronGeometry(astSize, 1);
      
      // Deformar vértices para darle aspecto de roca irregular
      const posAttr = astGeo.attributes.position;
      for (let i = 0; i < posAttr.count; i++) {
        const vx = posAttr.getX(i);
        const vy = posAttr.getY(i);
        const vz = posAttr.getZ(i);
        const noise = 0.8 + Math.random() * 0.4;
        posAttr.setXYZ(i, vx * noise, vy * noise, vz * noise);
      }
      astGeo.computeVertexNormals();

      const astMat = new THREE.MeshStandardMaterial({
        map: astTexture,
        roughness: 0.85,
        metalness: 0.15,
        color: 0xa1a1aa
      });

      const astMesh = new THREE.Mesh(astGeo, astMat);
      astMesh.position.set(
        Math.cos(angle) * distance,
        yOffset,
        Math.sin(angle) * distance
      );
      astMesh.rotation.set(Math.random() * Math.PI, Math.random() * Math.PI, 0);

      this.asteroidGroup.add(astMesh);

      // Metadatos para click e inspección
      const objRef = {
        id: `asteroid-${idx}`,
        mesh: astMesh,
        nodeData: {
          id: `asteroid-${idx}`,
          name: person.name,
          role: "Pool de Talento (Sin Rol Asignado)",
          acronym: "AST",
          pillarId: "asteroid-belt",
          pillarName: "Cinturón de Asteroides (Pool sin rol)",
          tier: "asteroid",
          color: "#94a3b8",
          size: astSize,
          tech: [person.sap, person.location, "AI&DATA Pool"].filter(Boolean),
          location: person.location || "ADMX",
          email: person.email || "",
          sapCategory: person.sap,
          hasRole: "NO",
          bio: `${person.name} es un practitioner del Offering de AI&DATA en espera o preparación para asignación de un Contribution Role oficial en PY27.`,
          responsibilities: [
            "Participación en proyectos cliente y capacitaciones",
            "Disponible para postulación a roles abiertos de contribución",
            "Alineación con Talent Group y monitoreo de horas"
          ]
        },
        type: "asteroid",
        orbitRadius: distance,
        orbitSpeed: 0.0018 + (Math.random() - 0.5) * 0.0006,
        angle: angle,
        worldPos: new THREE.Vector3()
      };

      this.celestialObjects.push(objRef);
      astMesh.userData = objRef;
    });

    // Anillo sutil del cinturón de asteroides
    const ringGeo = new THREE.RingGeometry(beltInnerR - 5, beltOuterR + 5, 128);
    const ringMat = new THREE.MeshBasicMaterial({
      color: 0x475569,
      side: THREE.DoubleSide,
      transparent: true,
      opacity: 0.06
    });
    const beltPlane = new THREE.Mesh(ringGeo, ringMat);
    beltPlane.rotation.x = Math.PI / 2;
    this.scene.add(beltPlane);

    console.log(`✨ Cinturón de asteroides creado con ${asteroidCount} practitioners sin rol asignado.`);
  }

'''

new_text = text[:start_idx] + clean_replacement + text[end_idx:]
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(new_text)

print('Successfully repaired setupComet and createAsteroidBelt!')
