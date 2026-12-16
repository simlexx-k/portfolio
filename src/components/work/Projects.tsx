import { getPosts } from "@/utils/utils";
import { Card, Column, Grid, Heading, Media, Row, Text } from "@once-ui-system/core";
import { ProjectCard } from "@/components";
import { home } from "@/resources";

interface ProjectsProps {
  range?: [number, number?];
  exclude?: string[];
  visibility?: "public" | "private";
}

export function Projects({ range, exclude, visibility }: ProjectsProps) {
  let allProjects = getPosts(["src", "app", "work", "projects"]);

  if (visibility) {
    allProjects = allProjects.filter((post) => post.metadata.visibility === visibility);
  }

  // Exclude by slug (exact match)
  if (exclude && exclude.length > 0) {
    allProjects = allProjects.filter((post) => !exclude.includes(post.slug));
  }

  const sortedProjects = allProjects.sort((a, b) => {
    const aFeatured = home.featured.display && `/work/${a.slug}` === home.featured.href;
    const bFeatured = home.featured.display && `/work/${b.slug}` === home.featured.href;
    return Number(bFeatured) - Number(aFeatured) || Number(b.metadata.featured) - Number(a.metadata.featured) || new Date(b.metadata.publishedAt).getTime() - new Date(a.metadata.publishedAt).getTime();
  });

  const displayedProjects = range
    ? sortedProjects.slice(range[0] - 1, range[1] ?? sortedProjects.length)
    : sortedProjects;

  if (visibility === "private") {
    return (
      <Grid fillWidth columns="2" s={{ columns: 1 }} gap="16">
        {displayedProjects.map((post) => (
          <Card
            key={post.slug}
            href={`/work/${post.slug}`}
            fillWidth
            direction="column"
            padding="8"
            gap="0"
            radius="l"
            background="surface"
            border="neutral-alpha-weak"
            transition="micro-medium"
          >
            {post.metadata.image && (
              <Media
                src={post.metadata.image}
                alt={post.metadata.imageAlt || post.metadata.title}
                aspectRatio="16 / 9"
                sizes="(max-width: 768px) 100vw, 480px"
                radius="m"
                border="neutral-alpha-weak"
              />
            )}
            <Column fillWidth gap="12" padding="16" flex={1}>
              <Text variant="label-default-s" onBackground="brand-weak">{post.metadata.tag}</Text>
              <Heading as="h3" variant="heading-strong-l" wrap="balance">{post.metadata.title}</Heading>
              <Text variant="body-default-s" onBackground="neutral-weak">{post.metadata.summary}</Text>
              <Row fillWidth vertical="center" gap="8" paddingTop="8">
                <Text variant="label-default-s" onBackground="neutral-medium">Private project</Text>
                <Row flex={1} horizontal="end">
                  <Text variant="label-strong-s" onBackground="brand-weak">Case study →</Text>
                </Row>
              </Row>
            </Column>
          </Card>
        ))}
      </Grid>
    );
  }

  return (
    <Column fillWidth gap="xl" marginBottom="40" paddingX="l">
      {displayedProjects.map((post, index) => (
        <ProjectCard
          priority={index < 2}
          key={post.slug}
          href={`/work/${post.slug}`}
          images={post.metadata.images}
          imageAlts={post.metadata.imageAlts}
          title={post.metadata.title}
          tag={post.metadata.visibility === "private" ? `Private · ${post.metadata.tag}` : post.metadata.tag}
          description={post.metadata.summary}
          content={post.content}
          avatars={post.metadata.team?.map((member) => ({ src: member.avatar })) || []}
          link={post.metadata.link || ""}
        />
      ))}
    </Column>
  );
}
