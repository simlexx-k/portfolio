"use client";

import { AvatarGroup, Carousel } from "@once-ui-system/core";
import Link from "next/link";

interface ProjectCardProps {
  href: string;
  priority?: boolean;
  images: string[];
  title: string;
  content: string;
  description: string;
  avatars: { src: string }[];
  link: string;
  tag?: string;
}

export const ProjectCard: React.FC<ProjectCardProps> = ({
  href, images = [], title, content, description, avatars, link, tag,
}) => (
  <article className="portfolio-project">
    {tag && <span className="project-tag">{tag}</span>}
    <h2>{title}</h2>
    {description && <p>{description}</p>}
    {images.length > 0 && <Carousel sizes="(max-width: 960px) 100vw, 960px" items={images.map(image => ({ slide: image, alt: title }))} />}
    {avatars?.length > 0 && <AvatarGroup avatars={avatars} size="m" reverse />}
    <div className="portfolio-project-links">
      {content.trim() && <Link href={href}>Read case study →</Link>}
      {link && <a href={link}>View source or project ↗</a>}
    </div>
  </article>
);
