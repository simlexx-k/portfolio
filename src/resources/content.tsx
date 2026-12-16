import { About, Blog, Gallery, Home, Newsletter, Person, Social, Work } from "@/types";
import { Line, Row, Text } from "@once-ui-system/core";

const person: Person = {
  firstName: "Simon",
  lastName: "Kosgei",
  name: "Simon Kiptoo Kosgei",
  role: "Applied Data Scientist & ML Systems Engineer",
  avatar: "/images/avatar.jpg",
  email: process.env.NEXT_PUBLIC_CONTACT_EMAIL || "",
  location: "Africa/Nairobi",
  languages: ["English", "Kiswahili"],
};

const newsletter: Newsletter = {
  display: false,
  title: "Research notes",
  description: "Notes on applied machine learning and systems engineering.",
};

const social: Social = [
  { name: "GitHub", icon: "github", link: "https://github.com/simlexx-k" },
  { name: "LinkedIn", icon: "linkedin", link: "https://www.linkedin.com/in/simon-kosgei-756341195/" },
  { name: "X", icon: "x", link: "https://x.com/simlexx0" },
  ...(person.email ? [{ name: "Email", icon: "email", link: `mailto:${person.email}` }] : []),
];

const home: Home = {
  path: "/",
  image: "/images/og/home.jpg",
  label: "Home",
  title: `${person.name} | Applied Data Science & ML Engineering`,
  description: "Explore Simon Kosgei's applied machine learning research, computer vision, and data systems projects in Kenya.",
  headline: "From research to real-world data systems.",
  featured: {
    display: true,
    title: (
      <Row gap="12" vertical="center">
        <strong>RetinaVessel AI</strong>
        <Line background="brand-alpha-strong" vert height="20" />
        <Text marginRight="4" onBackground="brand-medium">Featured research</Text>
      </Row>
    ),
    href: "/work/retinavessel-ai",
  },
  subline: (
    <>I&apos;m Simon Kosgei, an applied data scientist and ML systems engineer.
      I build reproducible AI and data systems for healthcare, agriculture and education.</>
  ),
};

const about: About = {
  path: "/about",
  label: "About",
  title: `About – ${person.name}`,
  description: "Data science undergraduate at the Open University of Kenya with a background in education and applied software engineering.",
  tableOfContent: { display: true, subItems: false },
  avatar: { display: true },
  calendar: { display: false, link: "" },
  intro: {
    display: true,
    title: "Profile",
    description: <>Based in Nairobi, Kenya, I combine applied machine learning, statistical analysis, and software engineering with experience in education. My interests include efficient computer vision, responsible AI, geospatial analytics, and deployable data systems. I value reproducible experiments, documented limitations, and software that is useful beyond a notebook.</>,
  },
  work: {
    display: true,
    title: "Experience",
    experiences: [
      {
        company: "Education sector",
        timeframe: "6+ years of experience",
        role: "Educator",
        achievements: [
          <>Bring classroom experience and a practical understanding of learners&apos; needs to education technology and data-informed decision-making.</>,
          <>Connect technical problem-solving with real operational challenges in schools.</>,
        ],
        images: [],
      },
      {
        company: "A3S Labs",
        timeframe: "Project-based",
        role: "Developer",
        achievements: [
          <>Develop web products, applied machine learning experiments, and real-time simulations.</>,
          <>Work across research, backend services, and interactive user interfaces.</>,
        ],
        images: [],
      },
    ],
  },
  studies: {
    display: true,
    title: "Education",
    institutions: [
      {
        name: "Open University of Kenya",
        description: <>Bachelor of Science in Data Science · Expected May 2027. Final-year research on robust and computationally efficient retinal blood vessel segmentation.</>,
      },
    ],
  },
  technical: {
    display: true,
    title: "Technical skills",
    skills: [
      {
        title: "Machine learning & computer vision",
        description: "Model development, segmentation, evaluation, robustness and resource-aware inference.",
        tags: [{ name: "Python" }, { name: "PyTorch" }, { name: "scikit-learn" }],
      },
      {
        title: "Statistics & data engineering",
        description: "Data quality, time-series forecasting, geospatial analytics and relational data systems.",
        tags: [{ name: "Pandas" }, { name: "SQL" }, { name: "PostgreSQL" }],
      },
      {
        title: "Full-stack & deployment",
        description: "API-driven applications, browser interfaces, Android development and containerized services.",
        tags: [{ name: "FastAPI" }, { name: "Next.js" }, { name: "TypeScript" }, { name: "Docker" }, { name: "Android" }],
      },
    ],
  },
};

const blog: Blog = {
  path: "/blog",
  label: "Blog",
  title: "Research and technology",
  description: "Technical essays on recent advances in applied AI, geospatial analytics, education technology and data systems.",
};

const work: Work = {
  path: "/work",
  label: "Projects",
  title: "Selected work",
  description: "Public research and selected private case studies in applied AI and software engineering by Simon Kosgei.",
};

const gallery: Gallery = {
  path: "/gallery",
  label: "Gallery",
  title: "Gallery",
  description: "Project photographs and media.",
  images: [],
};

export { person, social, newsletter, home, about, blog, work, gallery };
