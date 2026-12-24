
#!/usr/bin/env python3
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
EXPECTED_BRANCH = "feat/dev-site"
LOG_FILE = ROOT / "1.txt"

TARGETS = {
    Path("src/app/(external)/page.tsx"): r'''import Link from "next/link";
import {
  ArrowDown,
  ArrowRight,
  ArrowUpRight,
  Boxes,
  Code2,
  Github,
  Layers3,
  Terminal,
  Workflow,
} from "lucide-react";

import styles from "./landing.module.css";

const projects = [
  {
    name: "kumo-go",
    category: "ECOSYSTEM",
    description:
      "A collection of Go libraries and building blocks for dependable software.",
    href: "https://github.com/kumo-go",
    icon: Boxes,
    index: "01",
  },
  {
    name: "kconfig",
    category: "CONFIGURATION",
    description:
      "A unified configuration layer for loading, observing, and managing application settings.",
    href: "https://github.com/kumo-go/kconfig",
    icon: Layers3,
    index: "02",
  },
  {
    name: "status",
    category: "ERROR HANDLING",
    description:
      "Structured status values for consistent results across application boundaries.",
    href: "https://github.com/kumo-go/status",
    icon: Code2,
    index: "03",
  },
  {
    name: "melon",
    category: "APPLICATION",
    description:
      "Modular application infrastructure designed to grow with your services.",
    href: "https://github.com/kumo-go/melon",
    icon: Workflow,
    index: "04",
  },
];

const foundations = [
  {
    number: "01",
    title: "Go foundations",
    description:
      "Small, focused libraries that provide reusable foundations for Go applications.",
    tags: ["Go", "Libraries", "Open source"],
  },
  {
    number: "02",
    title: "Configuration",
    description:
      "Bring configuration sources and runtime settings together behind a consistent interface.",
    tags: ["Loading", "Observability", "Environment"],
  },
  {
    number: "03",
    title: "Application infrastructure",
    description:
      "Build applications from composable modules instead of accumulating framework-specific glue.",
    tags: ["Modules", "Composition", "Services"],
  },
];

export default function HomePage() {
  return (
    <main className={styles.site}>
      <header className={styles.header}>
        <Link href="/" className={styles.brand} aria-label="Kumo home">
          <span className={styles.brandMark}>K</span>
          <span>KUMO</span>
        </Link>

        <nav className={styles.nav} aria-label="Main navigation">
          <a href="#projects">Projects</a>
          <a href="#foundations">Foundations</a>
          <a href="#approach">Approach</a>
        </nav>

        <a
          className={styles.headerLink}
          href="https://github.com/kumo-go"
          target="_blank"
          rel="noreferrer"
        >
          <Github size={15} />
          <span>GitHub</span>
          <ArrowUpRight size={13} />
        </a>
      </header>

      <section className={styles.hero}>
        <div className={styles.heroMeta}>
          <span className={styles.statusDot} />
          <span>AN OPEN SOURCE SOFTWARE ECOSYSTEM</span>
          <span className={styles.metaLine} />
          <span>EST. 2026</span>
        </div>

        <div className={styles.heroContent}>
          <div className={styles.heroCopy}>
            <p className={styles.eyebrow}>SOFTWARE, BUILT TO FIT TOGETHER.</p>
            <h1>
              Build with
              <br />
              <span>confidence.</span>
            </h1>
            <p className={styles.heroDescription}>
              Kumo brings together practical Go libraries and application
              infrastructure. Independent building blocks, designed to work
              together.
            </p>

            <div className={styles.heroActions}>
              <a className={styles.primaryButton} href="#projects">
                Explore the projects
                <ArrowRight size={16} />
              </a>
              <a
                className={styles.secondaryButton}
                href="https://github.com/kumo-go"
                target="_blank"
                rel="noreferrer"
              >
                <Github size={16} />
                Browse source
              </a>
            </div>
          </div>

          <div className={styles.heroVisual} aria-label="Kumo system illustration">
            <div className={styles.visualTop}>
              <span>FIG. 001 — SYSTEM OVERVIEW</span>
              <span>KM / 01</span>
            </div>

            <div className={styles.visualGrid}>
              <div className={styles.orbit orbitOuter} />
              <div className={styles.orbit orbitInner} />
              <div className={styles.orbit orbitCore} />
              <div className={styles.visualCross horizontal} />
              <div className={styles.visualCross vertical} />
              <div className={styles.coreNode}>
                <span>K</span>
                <small>KUMO</small>
              </div>
              <div className={`${styles.node} ${styles.nodeTop}`}>
                <Boxes size={17} />
                <span>LIBRARIES</span>
              </div>
              <div className={`${styles.node} ${styles.nodeRight}`}>
                <Layers3 size={17} />
                <span>CONFIG</span>
              </div>
              <div className={`${styles.node} ${styles.nodeBottom}`}>
                <Workflow size={17} />
                <span>MODULES</span>
              </div>
              <div className={`${styles.node} ${styles.nodeLeft}`}>
                <Code2 size={17} />
                <span>STATUS</span>
              </div>
            </div>

            <div className={styles.visualBottom}>
              <span>COMPOSABLE BY DESIGN</span>
              <span className={styles.visualCoordinates}>31° 13' N / 121° 28' E</span>
            </div>
          </div>
        </div>

        <div className={styles.heroFoot}>
          <span>INDEPENDENT COMPONENTS. COHERENT SYSTEMS.</span>
          <a href="#projects">
            SCROLL TO EXPLORE <ArrowDown size={13} />
          </a>
        </div>
      </section>

      <section className={styles.projects} id="projects">
        <div className={styles.sectionHeading}>
          <div>
            <p className={styles.eyebrow}>01 / THE ECOSYSTEM</p>
            <h2>Tools with a purpose.</h2>
          </div>
          <p className={styles.sectionIntro}>
            Focused projects, each solving a distinct problem. Together, they
            form a foundation for building software.
          </p>
        </div>

        <div className={styles.projectGrid}>
          {projects.map((project) => {
            const Icon = project.icon;

            return (
              <a
                className={styles.projectCard}
                href={project.href}
                target="_blank"
                rel="noreferrer"
                key={project.name}
              >
                <div className={styles.projectCardTop}>
                  <span>{project.index} / {project.category}</span>
                  <ArrowUpRight size={17} />
                </div>
                <div className={styles.projectIcon}>
                  <Icon size={22} strokeWidth={1.5} />
                </div>
                <h3>{project.name}</h3>
                <p>{project.description}</p>
                <div className={styles.projectCardBottom}>
                  <span>VIEW PROJECT</span>
                  <ArrowRight size={14} />
                </div>
              </a>
            );
          })}
        </div>

        <div className={styles.projectFoot}>
          <span>MORE PROJECTS ARE PART OF THE ECOSYSTEM.</span>
          <a
            href="https://github.com/orgs/kumo-go/repositories"
            target="_blank"
            rel="noreferrer"
          >
            VIEW ALL REPOSITORIES <ArrowUpRight size={13} />
          </a>
        </div>
      </section>

      <section className={styles.foundations} id="foundations">
        <div className={styles.sectionHeading}>
          <div>
            <p className={styles.eyebrow}>02 / FOUNDATIONS</p>
            <h2>Start with the essentials.</h2>
          </div>
          <p className={styles.sectionIntro}>
            Good infrastructure should make the important parts of software
            easier to understand, compose, and maintain.
          </p>
        </div>

        <div className={styles.foundationList}>
          {foundations.map((item) => (
            <article className={styles.foundationItem} key={item.number}>
              <span className={styles.foundationNumber}>{item.number}</span>
              <div className={styles.foundationMain}>
                <h3>{item.title}</h3>
                <p>{item.description}</p>
              </div>
              <div className={styles.foundationTags}>
                {item.tags.map((tag) => (
                  <span key={tag}>{tag}</span>
                ))}
              </div>
              <ArrowUpRight className={styles.foundationArrow} size={18} />
            </article>
          ))}
        </div>
      </section>

      <section className={styles.approach} id="approach">
        <div className={styles.approachHeader}>
          <p className={styles.eyebrow}>03 / THE APPROACH</p>
          <h2>
            Less glue.
            <br />
            <span>More structure.</span>
          </h2>
          <p>
            Build on clear boundaries. Compose independent pieces. Keep the
            system understandable as it grows.
          </p>
        </div>

        <div className={styles.workflow}>
          <div className={styles.workflowLabel}>
            <Terminal size={15} />
            <span>A COMPOSABLE WORKFLOW</span>
          </div>
          <div className={styles.workflowSteps}>
            <div className={styles.workflowStep}>
              <span>01</span>
              <Boxes size={20} />
              <strong>Choose</strong>
              <small>Independent libraries</small>
            </div>
            <div className={styles.workflowConnector}>
              <span />
              <ArrowRight size={15} />
            </div>
            <div className={styles.workflowStep}>
              <span>02</span>
              <Layers3 size={20} />
              <strong>Compose</strong>
              <small>Clear interfaces</small>
            </div>
            <div className={styles.workflowConnector}>
              <span />
              <ArrowRight size={15} />
            </div>
            <div className={styles.workflowStep}>
              <span>03</span>
              <Workflow size={20} />
              <strong>Build</strong>
              <small>Coherent systems</small>
            </div>
          </div>
          <div className={styles.workflowFoot}>
            <span>SMALL PARTS, DELIBERATELY CONNECTED.</span>
            <span>KM / SYSTEM 001</span>
          </div>
        </div>
      </section>

      <section className={styles.callout}>
        <div className={styles.calloutMark}>K</div>
        <div>
          <p className={styles.eyebrow}>OPEN SOURCE. BUILT FOR DEVELOPERS.</p>
          <h2>Make something solid.</h2>
          <p>
            Explore the code, follow the projects, and build on the work.
          </p>
        </div>
        <a
          className={styles.primaryButton}
          href="https://github.com/kumo-go"
          target="_blank"
          rel="noreferrer"
        >
          Visit GitHub <ArrowUpRight size={16} />
        </a>
      </section>

      <footer className={styles.footer}>
        <Link href="/" className={styles.footerBrand}>
          <span className={styles.brandMark}>K</span>
          <span>KUMO</span>
        </Link>
        <span className={styles.footerCaption}>
          INDEPENDENT COMPONENTS. COHERENT SYSTEMS.
        </span>
        <span className={styles.copyright}>© 2026 KUMO</span>
      </footer>
    </main>
  );
}
''',
    Path("src/app/(external)/landing.module.css"): r''' .site {
  --paper: #cfcdc6;
  --paper-light: #e4e2db;
  --ink: #191917;
  --muted: #65645e;
  --line: rgba(25, 25, 23, 0.2);
  --accent: #a86b16;
  --mono: var(--font-geist-mono), "SFMono-Regular", Consolas, monospace;
  --serif: Georgia, "Times New Roman", serif;

  min-height: 100vh;
  overflow: hidden;
  color: var(--ink);
  background: var(--paper);
  font-family: Arial, Helvetica, sans-serif;
}

.site * {
  box-sizing: border-box;
}

.site a {
  color: inherit;
  text-decoration: none;
}

.header {
  height: 76px;
  padding: 0 6.25%;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid var(--line);
}

.brand,
.footerBrand {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  font-family: var(--mono);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.16em;
}

.brandMark {
  width: 29px;
  height: 29px;
  display: inline-grid;
  place-items: center;
  border: 1px solid var(--ink);
  font-family: var(--serif);
  font-size: 19px;
  font-weight: 400;
  letter-spacing: 0;
}

.nav {
  display: flex;
  align-items: center;
  gap: 34px;
  color: var(--muted);
  font-family: var(--mono);
  font-size: 11px;
}

.nav a,
.headerLink,
.projectCard,
.foundationItem {
  transition: color 180ms ease, background 180ms ease, border-color 180ms ease;
}

.nav a:hover,
.headerLink:hover {
  color: var(--accent);
}

.headerLink {
  display: inline-flex;
  align-items: center;
  gap: 9px;
  font-family: var(--mono);
  font-size: 11px;
}

.hero {
  padding: 52px 6.25% 0;
}

.heroMeta,
.eyebrow,
.visualTop,
.visualBottom,
.heroFoot,
.projectCardTop,
.projectCardBottom,
.projectFoot,
.foundationNumber,
.foundationTags,
.workflowLabel,
.workflowStep > span,
.workflowStep small,
.workflowFoot,
.footerCaption,
.copyright {
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.075em;
}

.heroMeta {
  display: flex;
  align-items: center;
  gap: 11px;
  color: var(--muted);
}

.statusDot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--accent);
}

.metaLine {
  width: 36px;
  height: 1px;
  background: var(--line);
}

.heroContent {
  min-height: 570px;
  display: grid;
  grid-template-columns: 1.04fr 0.96fr;
  align-items: center;
  gap: 5%;
  padding: 45px 0 48px;
}

.heroCopy {
  max-width: 590px;
  padding: 20px 0;
}

.eyebrow {
  margin: 0 0 24px;
  color: var(--accent);
  font-weight: 600;
}

.hero h1,
.sectionHeading h2,
.approach h2,
.callout h2 {
  margin: 0;
  font-family: var(--serif);
  font-weight: 400;
  letter-spacing: -0.065em;
}

.hero h1 {
  font-size: clamp(64px, 7.4vw, 112px);
  line-height: 0.94;
}

.hero h1 span,
.approach h2 span {
  color: #77756d;
  font-style: italic;
}

.heroDescription {
  max-width: 430px;
  margin: 29px 0 0;
  color: #55544e;
  font-size: 15px;
  line-height: 1.85;
}

.heroActions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 12px;
  margin-top: 34px;
}

.primaryButton,
.secondaryButton {
  min-height: 47px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 14px;
  padding: 0 19px;
  font-family: var(--mono);
  font-size: 11px;
  transition: background 180ms ease, color 180ms ease;
}

.primaryButton {
  color: var(--paper-light) !important;
  background: var(--ink);
}

.primaryButton:hover {
  background: var(--accent);
}

.secondaryButton {
  border: 1px solid var(--line);
}

.secondaryButton:hover {
  color: var(--paper-light);
  background: var(--ink);
}

.heroVisual {
  min-width: 0;
  height: 440px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  border: 1px solid rgba(25, 25, 23, 0.35);
  background:
    linear-gradient(rgba(25, 25, 23, 0.045) 1px, transparent 1px),
    linear-gradient(90deg, rgba(25, 25, 23, 0.045) 1px, transparent 1px);
  background-size: 28px 28px;
}

.visualTop,
.visualBottom {
  display: flex;
  justify-content: space-between;
  padding: 15px 17px;
  color: var(--muted);
  font-size: 9px;
}

.visualGrid {
  position: relative;
  width: min(100%, 390px);
  aspect-ratio: 1;
  margin: -2px auto 0;
}

.orbit {
  position: absolute;
  top: 50%;
  left: 50%;
  border: 1px solid rgba(25, 25, 23, 0.28);
  border-radius: 50%;
  transform: translate(-50%, -50%);
}

.orbitOuter {
  width: 88%;
  height: 88%;
  border-style: dashed;
}

.orbitInner {
  width: 64%;
  height: 64%;
}

.orbitCore {
  width: 39%;
  height: 39%;
  border-color: rgba(168, 107, 22, 0.65);
}

.visualCross {
  position: absolute;
  top: 50%;
  left: 50%;
  background: rgba(25, 25, 23, 0.15);
  transform: translate(-50%, -50%);
}

.horizontal {
  width: 100%;
  height: 1px;
}

.vertical {
  width: 1px;
  height: 100%;
}

.coreNode {
  position: absolute;
  top: 50%;
  left: 50%;
  width: 91px;
  height: 91px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 4px;
  border: 1px solid var(--ink);
  border-radius: 50%;
  background: var(--paper);
  transform: translate(-50%, -50%);
}

.coreNode > span {
  font-family: var(--serif);
  font-size: 35px;
}

.coreNode small {
  font-family: var(--mono);
  font-size: 8px;
  letter-spacing: 0.18em;
}

.node {
  position: absolute;
  z-index: 1;
  min-width: 83px;
  min-height: 56px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 5px;
  border: 1px solid var(--line);
  background: var(--paper);
}

.node svg {
  color: var(--accent);
}

.node span {
  font-family: var(--mono);
  font-size: 8px;
  letter-spacing: 0.08em;
}

.nodeTop {
  top: 1%;
  left: 50%;
  transform: translateX(-50%);
}

.nodeRight {
  top: 50%;
  right: 0;
  transform: translateY(-50%);
}

.nodeBottom {
  bottom: 1%;
  left: 50%;
  transform: translateX(-50%);
}

.nodeLeft {
  top: 50%;
  left: 0;
  transform: translateY(-50%);
}

.visualCoordinates {
  opacity: 0.65;
}

.heroFoot {
  min-height: 54px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-top: 1px solid var(--line);
  color: var(--muted);
  font-size: 9px;
}

.heroFoot a,
.projectFoot a {
  display: inline-flex;
  align-items: center;
  gap: 9px;
  color: var(--ink);
}

.projects,
.foundations,
.approach {
  padding: 112px 6.25%;
  border-top: 1px solid var(--line);
}

.projects {
  background: var(--paper-light);
}

.sectionHeading {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 40px;
  margin-bottom: 47px;
}

.sectionHeading .eyebrow {
  margin-bottom: 17px;
}

.sectionHeading h2 {
  font-size: clamp(42px, 5vw, 67px);
  line-height: 1;
}

.sectionIntro {
  max-width: 350px;
  margin: 0 0 4px;
  color: var(--muted);
  font-size: 13px;
  line-height: 1.8;
}

.projectGrid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
}

.projectCard {
  min-height: 310px;
  display: flex;
  flex-direction: column;
  padding: 21px 20px 19px;
  border-right: 1px solid var(--line);
}

.projectCard:first-child {
  border-left: 1px solid var(--line);
}

.projectCard:hover {
  color: var(--paper-light);
  background: var(--ink);
}

.projectCardTop,
.projectCardBottom {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 9px;
}

.projectCardTop {
  color: var(--muted);
}

.projectCard:hover .projectCardTop,
.projectCard:hover .projectCardBottom {
  color: #c5c1b5;
}

.projectIcon {
  width: 48px;
  height: 48px;
  display: grid;
  place-items: center;
  margin-top: 43px;
  border: 1px solid var(--line);
}

.projectIcon svg {
  color: var(--accent);
}

.projectCard h3 {
  margin: 19px 0 9px;
  font-family: var(--serif);
  font-size: 27px;
  font-weight: 400;
  letter-spacing: -0.04em;
}

.projectCard p {
  margin: 0;
  color: var(--muted);
  font-size: 12px;
  line-height: 1.7;
}

.projectCard:hover p {
  color: #c5c1b5;
}

.projectCardBottom {
  margin-top: auto;
  padding-top: 25px;
}

.projectFoot {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-top: 19px;
  color: var(--muted);
  font-size: 9px;
}

.foundations {
  background: var(--paper);
}

.foundationList {
  border-top: 1px solid var(--line);
}

.foundationItem {
  min-height: 145px;
  display: grid;
  grid-template-columns: 70px minmax(0, 1fr) minmax(200px, 0.65fr) 25px;
  align-items: center;
  gap: 25px;
  padding: 23px 10px;
  border-bottom: 1px solid var(--line);
}

.foundationItem:hover {
  padding-right: 18px;
  padding-left: 18px;
  background: rgba(255, 255, 255, 0.17);
}

.foundationNumber {
  align-self: start;
  padding-top: 9px;
  color: var(--accent);
}

.foundationMain h3 {
  margin: 0 0 9px;
  font-family: var(--serif);
  font-size: 28px;
  font-weight: 400;
  letter-spacing: -0.04em;
}

.foundationMain p {
  max-width: 490px;
  margin: 0;
  color: var(--muted);
  font-size: 12px;
  line-height: 1.7;
}

.foundationTags {
  display: flex;
  flex-wrap: wrap;
  gap: 7px;
  color: var(--muted);
  font-size: 9px;
}

.foundationTags span {
  padding: 7px 9px;
  border: 1px solid var(--line);
}

.foundationArrow {
  color: var(--muted);
}

.approach {
  display: grid;
  grid-template-columns: 0.85fr 1.15fr;
  align-items: center;
  gap: 8%;
  color: #e4e2db;
  background: #191917;
  border-color: #45443f;
}

.approach .eyebrow {
  color: #d5a44e;
}

.approach h2 {
  font-size: clamp(55px, 6vw, 82px);
  line-height: 0.98;
}

.approach h2 span {
  color: #8c8a80;
}

.approachHeader > p:last-child {
  max-width: 360px;
  margin: 25px 0 0;
  color: #aaa89f;
  font-size: 13px;
  line-height: 1.8;
}

.workflow {
  border: 1px solid #55534b;
  background: #20201d;
}

.workflowLabel,
.workflowFoot {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px 19px;
  color: #aaa89f;
  font-size: 9px;
}

.workflowLabel {
  justify-content: flex-start;
  gap: 10px;
  border-bottom: 1px solid #45443f;
}

.workflowLabel svg {
  color: #d5a44e;
}

.workflowSteps {
  min-height: 210px;
  display: flex;
  align-items: center;
  justify-content: space-around;
  padding: 25px 12px;
}

.workflowStep {
  width: 28%;
  min-height: 135px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 10px;
  border: 1px solid #55534b;
  text-align: center;
}

.workflowStep > span,
.workflowStep small {
  color: #aaa89f;
  font-size: 9px;
}

.workflowStep svg {
  color: #d5a44e;
}

.workflowStep strong {
  font-family: var(--serif);
  font-size: 19px;
  font-weight: 400;
}

.workflowConnector {
  display: flex;
  align-items: center;
  color: #d5a44e;
}

.workflowConnector span {
  width: 10px;
  height: 1px;
  background: #77756d;
}

.workflowFoot {
  border-top: 1px solid #45443f;
  font-size: 8px;
}

.callout {
  display: flex;
  align-items: center;
  gap: 28px;
  padding: 75px 6.25%;
  border-top: 1px solid var(--line);
}

.calloutMark {
  width: 70px;
  height: 70px;
  flex: 0 0 auto;
  display: grid;
  place-items: center;
  border: 1px solid var(--ink);
  font-family: var(--serif);
  font-size: 43px;
}

.callout .eyebrow {
  margin-bottom: 10px;
  font-size: 9px;
}

.callout h2 {
  font-size: 39px;
}

.callout > div:nth-child(2) > p:last-child {
  margin: 9px 0 0;
  color: var(--muted);
  font-size: 12px;
}

.callout .primaryButton {
  margin-left: auto;
}

.footer {
  min-height: 85px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  padding: 0 6.25%;
  border-top: 1px solid var(--line);
}

.footerCaption,
.copyright {
  color: var(--muted);
  font-size: 9px;
}

@media (max-width: 1000px) {
  .heroContent {
    grid-template-columns: 1fr 0.85fr;
    gap: 3%;
  }

  .heroVisual {
    height: 370px;
  }

  .projectGrid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .projectCard:nth-child(3) {
    border-left: 1px solid var(--line);
  }

  .projectCard:nth-child(n + 3) {
    border-top: 1px solid var(--line);
  }

  .approach {
    grid-template-columns: 1fr;
    gap: 50px;
  }
}

@media (max-width: 680px) {
  .header {
    height: 64px;
    padding: 0 5%;
  }

  .nav {
    display: none;
  }

  .hero,
  .projects,
  .foundations,
  .approach {
    padding-right: 5%;
    padding-left: 5%;
  }

  .hero {
    padding-top: 34px;
  }

  .heroMeta {
    flex-wrap: wrap;
    font-size: 8px;
  }

  .heroContent {
    grid-template-columns: 1fr;
    gap: 35px;
    padding: 55px 0 35px;
  }

  .hero h1 {
    font-size: clamp(62px, 15vw, 90px);
  }

  .heroDescription {
    font-size: 14px;
  }

  .heroVisual {
    height: auto;
    aspect-ratio: 1 / 1.05;
  }

  .visualGrid {
    width: min(88%, 330px);
  }

  .heroFoot {
    gap: 15px;
    font-size: 8px;
  }

  .heroFoot > span {
    max-width: 55%;
  }

  .projects,
  .foundations,
  .approach {
    padding-top: 76px;
    padding-bottom: 76px;
  }

  .sectionHeading {
    display: block;
    margin-bottom: 32px;
  }

  .sectionHeading h2 {
    font-size: 48px;
  }

  .sectionIntro {
    margin-top: 20px;
  }

  .projectGrid {
    grid-template-columns: 1fr;
  }

  .projectCard,
  .projectCard:first-child,
  .projectCard:nth-child(3) {
    min-height: 265px;
    border: 0;
    border-right: 1px solid var(--line);
    border-bottom: 1px solid var(--line);
    border-left: 1px solid var(--line);
  }

  .projectCard:nth-child(n + 2) {
    border-top: 0;
  }

  .projectIcon {
    margin-top: 28px;
  }

  .projectFoot {
    align-items: flex-start;
    gap: 15px;
    line-height: 1.7;
  }

  .foundationItem {
    grid-template-columns: 35px minmax(0, 1fr) 20px;
    gap: 12px;
    padding: 24px 4px;
  }

  .foundationMain h3 {
    font-size: 24px;
  }

  .foundationTags {
    grid-column: 2;
  }

  .foundationArrow {
    grid-column: 3;
    grid-row: 1;
  }

  .approach h2 {
    font-size: 65px;
  }

  .workflowSteps {
    min-height: 175px;
    padding: 18px 5px;
  }

  .workflowStep {
    min-height: 120px;
    width: 29%;
    gap: 8px;
  }

  .workflowStep strong {
    font-size: 16px;
  }

  .workflowStep small {
    font-size: 7px;
  }

  .workflowConnector span {
    width: 4px;
  }

  .workflowFoot {
    gap: 10px;
    font-size: 7px;
  }

  .callout {
    align-items: flex-start;
    flex-wrap: wrap;
    padding: 55px 5%;
  }

  .calloutMark {
    width: 52px;
    height: 52px;
    font-size: 32px;
  }

  .callout h2 {
    font-size: 32px;
  }

  .callout > div:nth-child(2) {
    flex: 1;
    min-width: 200px;
  }

  .callout .primaryButton {
    margin-left: 80px;
  }

  .footer {
    min-height: 100px;
    flex-wrap: wrap;
    padding: 20px 5%;
  }

  .footerCaption {
    display: none;
  }
}

@media (prefers-reduced-motion: reduce) {
  .site *,
  .site *::before,
  .site *::after {
    scroll-behavior: auto !important;
    transition-duration: 0.01ms !important;
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
  }
}
'''.lstrip(),
}


def run_git(*args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def log(message: str) -> None:
    timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
    line = f"[{timestamp}] {message}"
    print(line)
    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(line + "\n")


def atomic_write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    fd, temp_name = tempfile.mkstemp(
        prefix=f".{path.name}.",
        suffix=".tmp",
        dir=path.parent,
    )

    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as file:
            file.write(content)
            file.flush()
            os.fsync(file.fileno())

        os.replace(temp_name, path)
    except Exception:
        try:
            os.unlink(temp_name)
        except FileNotFoundError:
            pass
        raise


def main() -> int:
    if not (ROOT / ".git").exists() and not (ROOT / ".git").is_file():
        print(f"ERROR: not a Git repository: {ROOT}", file=sys.stderr)
        return 1

    branch = run_git("branch", "--show-current")
    if branch != EXPECTED_BRANCH:
        print(
            f"ERROR: expected branch {EXPECTED_BRANCH!r}, "
            f"but current branch is {branch!r}.",
            file=sys.stderr,
        )
        return 1

    missing = [str(path) for path in TARGETS if not (ROOT / path).is_file()]
    if missing:
        print("ERROR: target files not found:", file=sys.stderr)
        for path in missing:
            print(f"  - {path}", file=sys.stderr)
        return 1

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup_root = ROOT / ".homepage-backup" / timestamp

    originals: dict[Path, bytes] = {}
    written: list[Path] = []

    LOG_FILE.write_text("", encoding="utf-8")

    log(f"Repository: {ROOT}")
    log(f"Branch: {branch}")
    log(f"Backup: {backup_root.relative_to(ROOT)}")
    log("Preparing homepage replacement.")

    try:
        # Back up every target before changing either file.
        for relative_path in TARGETS:
            source = ROOT / relative_path
            backup = backup_root / relative_path
            backup.parent.mkdir(parents=True, exist_ok=True)

            originals[relative_path] = source.read_bytes()
            shutil.copy2(source, backup)
            log(f"Backed up: {relative_path}")

        # Replace the page and its stylesheet.
        for relative_path, content in TARGETS.items():
            destination = ROOT / relative_path
            atomic_write(destination, content)
            written.append(relative_path)
            log(f"Replaced: {relative_path}")

        log("Homepage replacement completed.")
        log("No routes, layouts, dashboard files, or dependencies were changed.")
        log("Backup is retained; remove it manually after reviewing the result.")

        print()
        print("Homepage replaced successfully.")
        print(f"Backup: {backup_root}")
        print(f"Log:    {LOG_FILE}")
        print()
        print("Next:")
        print("  pnpm lint")
        print("  pnpm build")
        return 0

    except Exception as error:
        log(f"ERROR: {type(error).__name__}: {error}")
        log("Starting rollback.")

        rollback_errors = []

        for relative_path in reversed(written):
            try:
                atomic_write(
                    ROOT / relative_path,
                    originals[relative_path].decode("utf-8"),
                )
                log(f"Rolled back: {relative_path}")
            except Exception as rollback_error:
                rollback_errors.append((relative_path, rollback_error))
                log(f"ROLLBACK FAILED: {relative_path}: {rollback_error}")

        if rollback_errors:
            log("Rollback was incomplete. Original backups are retained.")
            print(
                "ERROR: replacement failed and rollback was incomplete. "
                f"Check {LOG_FILE} and {backup_root}.",
                file=sys.stderr,
            )
        else:
            log("Rollback completed.")
            print(
                f"ERROR: replacement failed; original files restored. "
                f"See {LOG_FILE}.",
                file=sys.stderr,
            )

        return 1


if __name__ == "__main__":
    raise SystemExit(main())
