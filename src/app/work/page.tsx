import { Column, Heading, Meta, Schema, Text, Line, RevealFx } from "@once-ui-system/core";
import { baseURL, about, person, work } from "@/resources";
import { Projects } from "@/components/work/Projects";

export async function generateMetadata() {
  return Meta.generate({
    title: work.title,
    description: work.description,
    baseURL: baseURL,
    image: `/api/og/generate?title=${encodeURIComponent(work.title)}`,
    path: work.path,
  });
}

export default function Work() {
  return (
    <Column maxWidth="m" paddingTop="24">
      <Schema
        as="webPage"
        baseURL={baseURL}
        path={work.path}
        title={work.title}
        description={work.description}
        image={`/api/og/generate?title=${encodeURIComponent(work.title)}`}
        author={{
          name: person.name,
          url: `${baseURL}${about.path}`,
          image: `${baseURL}${person.avatar}`,
        }}
      />
      <Heading marginBottom="l" variant="heading-strong-xl" align="center">
        {work.title}
      </Heading>
      <Column fillWidth gap="24" marginBottom="32">
        <Heading as="h2" variant="heading-strong-l" paddingX="l">Public projects</Heading>
        <RevealFx className="portfolio-reveal" translateY="12">
          <Projects visibility="public" />
        </RevealFx>
      </Column>
      <Line fillWidth />
      <Column id="private-projects" fillWidth gap="24" paddingX="l" paddingTop="32" paddingBottom="40">
        <Column fillWidth gap="8">
          <Heading as="h2" variant="display-strong-s">Private projects</Heading>
          <Text variant="body-default-m" onBackground="neutral-weak">
            Selected case studies from ongoing software, research and product development. Source repositories remain private.
          </Text>
        </Column>
        <RevealFx className="portfolio-reveal" translateY="12" delay={0.1}>
          <Projects visibility="private" />
        </RevealFx>
      </Column>
    </Column>
  );
}
