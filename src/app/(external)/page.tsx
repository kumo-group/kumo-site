import Link from "next/link";

import { ArrowDown, ArrowRight, ArrowUpRight, Boxes, Code2, Layers3, Terminal, Workflow } from "lucide-react";

import styles from "./landing.module.css";

const projects = [
  {
    name: "kumo-go",
    category: "ECOSYSTEM",
    description: "A collection of Go libraries and building blocks for dependable software.",
    href: "https://github.com/kumo-go",
    icon: Boxes,
    index: "01",
  },
  {
    name: "kconfig",
    category: "CONFIGURATION",
    description: "A unified configuration layer for loading, observing, and managing application settings.",
    href: "https://github.com/kumo-go/kconfig",
    icon: Layers3,
    index: "02",
  },
  {
    name: "status",
    category: "ERROR HANDLING",
    description: "Structured status values for consistent results across application boundaries.",
    href: "https://github.com/kumo-go/status",
    icon: Code2,
    index: "03",
  },
  {
    name: "melon",
    category: "APPLICATION",
    description: "Modular application infrastructure designed to grow with your services.",
    href: "https://github.com/kumo-go/melon",
    icon: Workflow,
    index: "04",
  },
];

const foundations = [
  {
    number: "01",
    title: "Go foundations",
    description: "Small, focused libraries that provide reusable foundations for Go applications.",
    tags: ["Go", "Libraries", "Open source"],
  },
  {
    number: "02",
    title: "Configuration",
    description: "Bring configuration sources and runtime settings together behind a consistent interface.",
    tags: ["Loading", "Observability", "Environment"],
  },
  {
    number: "03",
    title: "Application infrastructure",
    description: "Build applications from composable modules instead of accumulating framework-specific glue.",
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
          <Link href="/docs/dashboard">Documents</Link>
        </nav>

        <a className={styles.headerLink} href="https://github.com/kumo-go" target="_blank" rel="noreferrer">
          <Code2 size={15} />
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
              Kumo brings together practical Go libraries and application infrastructure. Independent building blocks,
              designed to work together.
            </p>

            <div className={styles.heroActions}>
              <a className={styles.primaryButton} href="#projects">
                Explore the projects
                <ArrowRight size={16} />
              </a>
              <a className={styles.secondaryButton} href="https://github.com/kumo-go" target="_blank" rel="noreferrer">
                <Code2 size={16} />
                Browse source
              </a>
            </div>
          </div>

          <div className={styles.heroVisual} role="img" aria-label="Kumo system illustration">
            <div className={styles.visualTop}>
              <span>FIG. 001 — SYSTEM OVERVIEW</span>
              <span>KM / 01</span>
            </div>

            <div className={styles.visualGrid}>
              <div className={`${styles.orbit} ${styles.orbitOuter}`} />
              <div className={`${styles.orbit} ${styles.orbitInner}`} />
              <div className={`${styles.orbit} ${styles.orbitCore}`} />
              <div className={`${styles.visualCross} ${styles.horizontal}`} />
              <div className={`${styles.visualCross} ${styles.vertical}`} />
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
            Focused projects, each solving a distinct problem. Together, they form a foundation for building software.
          </p>
        </div>

        <div className={styles.projectGrid}>
          {projects.map((project) => {
            const Icon = project.icon;

            return (
              <a className={styles.projectCard} href={project.href} target="_blank" rel="noreferrer" key={project.name}>
                <div className={styles.projectCardTop}>
                  <span>
                    {project.index} / {project.category}
                  </span>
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
          <a href="https://github.com/orgs/kumo-go/repositories" target="_blank" rel="noreferrer">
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
            Good infrastructure should make the important parts of software easier to understand, compose, and maintain.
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
          <p>Build on clear boundaries. Compose independent pieces. Keep the system understandable as it grows.</p>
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
          <p>Explore the code, follow the projects, and build on the work.</p>
        </div>
        <a className={styles.primaryButton} href="https://github.com/kumo-go" target="_blank" rel="noreferrer">
          Visit GitHub <ArrowUpRight size={16} />
        </a>
      </section>

      <footer className={styles.footer}>
        <Link href="/" className={styles.footerBrand}>
          <span className={styles.brandMark}>K</span>
          <span>KUMO</span>
        </Link>
        <span className={styles.footerCaption}>INDEPENDENT COMPONENTS. COHERENT SYSTEMS.</span>
        <span className={styles.copyright}>© 2026 KUMO</span>
      </footer>
    </main>
  );
}
