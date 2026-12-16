import { Meta, Schema } from "@once-ui-system/core";
import { home, about, person, baseURL } from "@/resources";
import { Projects } from "@/components/work/Projects";
import Link from "next/link";

export async function generateMetadata() {
  return Meta.generate({
    title: home.title,
    description: home.description,
    baseURL,
    path: home.path,
    image: home.image,
  });
}

export default function Home() {
  return (
    <main className="portfolio-home">
      <Schema as="webPage" baseURL={baseURL} path={home.path} title={home.title}
        description={home.description} image={home.image}
        author={{ name: person.name, url: `${baseURL}${about.path}`, image: `${baseURL}${person.avatar}` }} />
      <section className="portfolio-hero" aria-labelledby="hero-title">
        <div className="portfolio-identity">
          <span className="portfolio-monogram" aria-hidden="true">SK</span>
          <div><strong>{person.name}</strong><span>Nairobi, Kenya</span></div>
        </div>
        <p className="portfolio-role">{person.role}</p>
        <h1 id="hero-title">{home.headline}</h1>
        <p className="portfolio-subline">{home.subline}</p>
        <div className="portfolio-actions">
          <Link className="portfolio-button primary" href="/work">Explore projects <span aria-hidden="true">↗</span></Link>
          <Link className="portfolio-button" href="/about">About me</Link>
          <a className="portfolio-button" href="https://www.linkedin.com/in/simon-kosgei-756341195/">Connect on LinkedIn</a>
        </div>
        <div className="portfolio-focus">
          <div><strong>Computer vision</strong><span>Segmentation & efficient inference</span></div>
          <div><strong>Data science</strong><span>Statistics & reproducible ML</span></div>
          <div><strong>Data systems</strong><span>APIs & full-stack engineering</span></div>
        </div>
      </section>
      <section className="portfolio-work" aria-labelledby="work-title">
        <div className="portfolio-section-heading">
          <h2 id="work-title">Selected projects</h2>
          <a href="https://github.com/simlexx-k?tab=repositories">GitHub ↗</a>
        </div>
        <Projects />
      </section>
      <section className="portfolio-contact">
        <h2>Let’s connect</h2>
        <p>Interested in applied AI research, data science, or engineering opportunities?</p>
        <a className="portfolio-button primary" href="https://www.linkedin.com/in/simon-kosgei-756341195/">Message on LinkedIn ↗</a>
      </section>
    </main>
  );
}
