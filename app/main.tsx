import {useState,useEffect} from 'react';
import {createRoot} from 'react-dom/client';
import {MotionConfig,useReducedMotion} from 'motion/react';
import {useScrollReveal} from './useScrollReveal';
import {IsometricCubes} from './components/ui/background-cubes-grid';
import {CardContainer,CardBody,CardItem} from './components/ui/3d-card';
import {FloatingDock} from './components/ui/floating-dock';
import {TextGenerateEffect} from './components/ui/text-generate-effect';
import {IconHome,IconStack2,IconBriefcase,IconSchool,IconMail} from '@tabler/icons-react';
import {content} from './content';
import './style.css';

const projects=[
 ['Teleremont','FastAPI · React · PostgreSQL','https://teleremont.online'],
 ['inVision U','FastAPI · scikit-learn','https://github.com/1he0den/invisionU'],
 ['Uni-Portal','Django · Angular','https://github.com/1he0den/uni-portal']
];
const hasWebGL=Boolean(document.createElement('canvas').getContext('webgl2'));
function Portfolio(){
 const [lang,setLang]=useState<keyof typeof content>('ru');
 const t=content[lang], reduced=useReducedMotion();
 useEffect(()=>{
   document.documentElement.lang=lang;
   document.title=t.name+' · '+t.title;
   document.querySelector('meta[name="description"]')?.setAttribute('content',t.lead);
 },[lang,t]);
 useScrollReveal();
 const items=[
  {href:'#intro',title:t.home,icon:<IconHome/>},{href:'#projects',title:t.projects,icon:<IconStack2/>},
  {href:'#experience',title:t.work,icon:<IconBriefcase/>},{href:'#education',title:t.education,icon:<IconSchool/>},
  {href:'#contact',title:t.contact,icon:<IconMail/>}
 ];
 return <MotionConfig reducedMotion="user">
 <div className="terrain" aria-hidden="true">{hasWebGL&&<IsometricCubes cellSize={96} topColor="#cfff79" leftColor="#799b4c" rightColor="#a9cc69" glowColor="#fafcdf" idleRipples={false}/>}</div>
 <header><a className="monogram" href="#intro" aria-label={t.name}>rs<span>.</span></a>
 <div className="languages">{(['kk','ru','en'] as const).map(l=><button key={l} lang={l} data-testid={'lang-'+l} aria-pressed={lang===l} onClick={()=>setLang(l)}>{l.toUpperCase()}</button>)}</div></header>
 <main><section id="intro" data-section="intro" className="hero"><div className="hero-copy"><p className="eyebrow">{t.role}</p>
 <h1>{t.name.split(' ').map(w=><span key={w}>{w}</span>)}</h1>
 {reduced?<p className="lead">{t.lead}</p>:<TextGenerateEffect key={lang} words={t.lead}/>}
 <a className="cta" href="#projects">{t.projects} ↓</a></div>
 </section>
 <section id="projects" data-section="projects"><h2>{t.projects}</h2><div className="cards">{projects.map(([name,stack,url],i)=><CardContainer key={name} containerClassName="p-0 h-full" className="w-full h-full">
 <CardBody className="project w-full h-full"><CardItem translateZ={25} className={'art art'+i} aria-hidden="true">{i === 0 ? <img src="./teleremont.svg" alt="" width="434" height="100" /> : i === 1 ? <img src="./invision-u.svg" alt="" width="647" height="243" /> : <img src="./uni-portal.svg" alt="" width="322" height="93" />}</CardItem>
 <CardItem as="h3" translateZ={18}>{name}</CardItem><p>{t.cases[i]}</p><small>{stack}</small><a href={url}>{t.visit} ↗</a></CardBody></CardContainer>)}</div></section>
 <section id="experience"><h2>{t.work}</h2><article><small>{t.now}</small><h3>ONMI KZ</h3><strong>E-commerce Data Manager</strong><p>{t.job}</p></article><article><small>05 — 08 / 2026</small><h3>IT Dev Group</h3><strong>Frontend Developer</strong><p>{t.past}</p></article></section>
 <section id="education" data-section="education"><h2>{t.education}</h2><article><small>2024 — 2028</small><h3>KBTU</h3><p>{t.major}</p><p>{t.school}</p></article><article data-section="subjects"><h3>{t.subjects}</h3><ul>{t.courses.map(c=><li key={c}>{c}</li>)}</ul></article></section>
 <section className="pair"><div data-section="activities"><h2>{t.life}</h2><p>{t.gym}</p></div><div data-section="plans"><h2>{t.plans}</h2><p>{t.goal}</p></div></section>
 <section id="contact" data-section="contact"><h2>{t.contact}</h2><div className="links"><a href="mailto:r_sabyrov@kbtu.kz">{t.email} ↗</a><a href="https://t.me/backertwain">Telegram ↗</a><a href="https://github.com/1he0den">GitHub ↗</a></div><aside data-section="privacy"><strong>{t.privacy}</strong><p>{t.privacyText}</p></aside></section></main>
 <nav className="dock" aria-label={t.menu}><FloatingDock items={items}/></nav></MotionConfig>
}
createRoot(document.getElementById('root')!).render(<Portfolio/>);
