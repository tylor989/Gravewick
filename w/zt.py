# ================= THE GRASPING DEAD =================
# real arms, not planks: the same forearm and claw the dead already wear, reaching up
r("im=new T.InstancedMesh(handsG(),handsM,n),at=","im=new T.InstancedMesh(deadArm(),deadArmM,n),at=")
r("const handsG=()=>","const deadArmM=stuff({def:'SCULPT',scale:2.1,bump:.014,wear:.6,rough:.75}),deadArm=()=>keep('deadArm',()=>{const g=foreG[0][1].clone();g.rotateX(Math.PI);g.scale(1.75,1.75,1.75);g.translate(0,-.12,0);return g});deadArmM.color.setRGB(1.25,1.2,1);\nconst handsG=()=>")
r("[ringG,new T.MeshBasicMaterial({map:ringT","[1,1],[ringG,new T.MeshBasicMaterial({map:ringT")
r("if(a&&b)g.add(new T.Mesh(a,b));","if(a===1){const q=new T.InstancedMesh(deadArm(),deadArmM,1);q.setMatrixAt(0,new T.Matrix4());g.add(q)}else if(a&&b)g.add(new T.Mesh(a,b));")
i=s.index("const handsG=()=>keep('hands',");e=s.index("handsM.emissiveIntensity=.55;",i)+len("handsM.emissiveIntensity=.55;");s=s[:i]+s[e:]
