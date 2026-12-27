import React, { useState, useEffect, useRef } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import { OrbitControls } from '@react-three/drei';
import * as THREE from 'three';
import './App.css';

const API = '/notes';
const QUERY_POS = new THREE.Vector3(0,0,0);

function useForces(notes, results, setPositions) {
  const posRef = useRef(new Map());
  const velRef = useRef(new Map());
  useEffect(() => {
    const np = new Map();
    notes.forEach(n => { if (!posRef.current.has(n.id)) np.set(n.id, new THREE.Vector3((Math.random()-0.5)*5,(Math.random()-0.5)*5,(Math.random()-0.5)*5)); else np.set(n.id, posRef.current.get(n.id).clone()); });
    posRef.current = np;
    velRef.current = new Map(); notes.forEach(n => velRef.current.set(n.id, new THREE.Vector3()));
    setPositions(new Map(np));
  }, [notes]);
  useFrame((_, delta) => {
    notes.forEach(n => {
      const pos = posRef.current.get(n.id), vel = velRef.current.get(n.id);
      if (!pos || !vel) return;
      let force = new THREE.Vector3();
      if (results?.some(r => r.id === n.id)) {
        const disp = new THREE.Vector3().subVectors(QUERY_POS, pos);
        const d = disp.length();
        force.add(disp.normalize().multiplyScalar(0.8 * Math.min(d,3)));
      } else {
        const toQ = new THREE.Vector3().subVectors(QUERY_POS, pos);
        if (toQ.length() < 2) force.add(toQ.normalize().multiplyScalar(-0.3 * (2-toQ.length())));
      }
      notes.forEach(o => {
        if (o.id===n.id) return;
        const op = posRef.current.get(o.id); if (!op) return;
        const dv = new THREE.Vector3().subVectors(pos,op); const d = dv.length();
        if (d>0.001 && d<0.5) force.add(dv.normalize().multiplyScalar(0.05/d));
      });
      vel.add(force.multiplyScalar(delta)); vel.multiplyScalar(0.9);
      if (vel.length()>2) vel.setLength(2);
      pos.add(vel.clone().multiplyScalar(delta));
    });
    setPositions(new Map(posRef.current));
  });
}

function Sphere({ note, pos, isResult, onClick }) {
  return (
    <mesh position={pos} onClick={e=>{e.stopPropagation(); onClick(note);}}>
      <sphereGeometry args={[0.15,16,16]} />
      <meshStandardMaterial color={isResult?'#f39c12':'#4361ee'} emissive={isResult?'#ffaa00':'#112244'} emissiveIntensity={isResult?0.8:0.3}/>
    </mesh>
  );
}

export default function App() {
  const [notes, setNotes] = useState([]);
  const [results, setResults] = useState(null);
  const [positions, setPositions] = useState(new Map());
  const [query, setQuery] = useState('');
  const [selected, setSelected] = useState(null);

  useEffect(()=>{ fetch(API).then(r=>r.json()).then(setNotes); },[]);
  useForces(notes, results, setPositions);

  const search = async (e) => {
    e.preventDefault();
    if (!query.trim()) { setResults(null); return; }
    const res = await fetch(`${API}/search?q=${encodeURIComponent(query)}`);
    setResults(await res.json());
  };

  return (
    <div className="app-container">
      <div className="search-overlay"><form onSubmit={search}><input value={query} onChange={e=>setQuery(e.target.value)} placeholder="Search..."/><button>Search</button></form></div>
      {selected && <div className="tooltip"><h3>{selected.title}</h3><p>{selected.content}</p><button onClick={()=>setSelected(null)}>Close</button></div>}
      <Canvas camera={{position:[0,0,6]}}>
        <ambientLight intensity={0.5}/>
        <pointLight position={[10,10,10]}/>
        {notes.map(n => {
          const pos = positions.get(n.id); if (!pos) return null;
          const isResult = results?.some(r=>r.id===n.id);
          return <Sphere key={n.id} note={n} pos={pos} isResult={isResult} onClick={setSelected}/>;
        })}
        <OrbitControls/>
      </Canvas>
    </div>
  );
}
