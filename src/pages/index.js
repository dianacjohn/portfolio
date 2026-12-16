import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import Heading from '@theme/Heading';
import styles from './index.module.css';

const strengths = [
  {
    title: 'AI-ready documentation',
    description:
      'Structuring and chunking docs so AI assistants and agents can find the right answer.',
  },
  {
    title: 'Chatbot evaluation',
    description:
      'Testing AI answers against the source docs and finding where they fail quietly.',
  },
  {
    title: 'Docs-as-code',
    description:
      'Git, pull requests, and automated style, spelling, and link checks on every change.',
  },
];

export default function Home() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <Layout
      title="Home"
      description="Software engineer turned content engineer who builds and tests before documenting.">
      <header className={clsx('hero hero--primary', styles.heroBanner)}>
        <div className="container">
          <Heading as="h1" className="hero__title">
            {siteConfig.title}
          </Heading>
          <p className="hero__subtitle">
            Software engineer turned content engineer who builds and tests
            before documenting.
          </p>
          <div className={styles.buttons}>
            <Link
              className="button button--secondary button--lg margin-horiz--sm margin-vert--sm"
              to="/blog">
              Read my blog
            </Link>
            <Link
              className="button button--secondary button--lg margin-horiz--sm margin-vert--sm"
              to="/how-i-built-this">
              How I built this site
            </Link>
            <Link
              className="button button--secondary button--lg margin-horiz--sm margin-vert--sm"
              to="/projects">
              See my work
            </Link>
          </div>
        </div>
      </header>
      <main className="container margin-vert--xl">
        <div className="row">
          {strengths.map(({title, description}) => (
            <div key={title} className="col col--4 margin-bottom--lg">
              <Heading as="h2">{title}</Heading>
              <p>{description}</p>
            </div>
          ))}
        </div>
      </main>
    </Layout>
  );
}