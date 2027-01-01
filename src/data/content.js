// All the text on the site lives here. Change it, save, and the page updates.

export const me = {
  name: 'Deivi Boja',
  role: 'Junior full-stack developer',
  place: 'Tirana, Albania',
  email: 'deiviboja3@gmail.com',
  github: 'https://github.com/deivi313',
  linkedin: 'https://www.linkedin.com/in/deivi-boja-884462348',
  cv: '/Deivi_Boja_CV.pdf',
}

// The order here is the order in the menu. `id` must match the building names in art/build.py.
export const places = [
  { id: 'projects', title: 'Projects', building: 'the inn' },
  { id: 'skills', title: 'Skills', building: 'the smithy' },
  { id: 'experience', title: 'Experience', building: 'the guild hall' },
  { id: 'about', title: 'About', building: 'the cottage' },
  { id: 'cv', title: 'CV', building: 'the notice board' },
  { id: 'contact', title: 'Contact', building: 'the post stall' },
]

// To add a project, copy one block. `live` and `code` can stay null: their buttons only show when there is a link.
// Covers are pixel art from art/extras.py. Screenshots go in public/shots (1200 x 675 looks best).
export const projects = [
  {
    id: 'checko',
    name: 'checko.al',
    summary: 'An online shop for drinks and bar supplies, with free delivery and payment in cash at the door.',
    team: 'Solo project',
    cover: '/art/cover-checko.webp',
    shot: '/shots/checko.webp',
    shotAlt: 'The checko.al home page with the headline “Drinks and supplies, from the warehouse to your door”.',
    live: 'https://checko.al',
    code: null,
    work: [
      'Storefront in Albanian, English and Italian, with search, filters, a saved cart and guest checkout.',
      'Back office for stock, orders, customers, reviews and support messages, with PDF invoices.',
      'Every total is calculated from the database, and stock is locked during checkout so the last bottle is never sold twice.',
      'Secure accounts: hashed passwords, sessions kept in the database, rate limits and checks against forged requests.',
    ],
    tech: ['Next.js', 'React', 'TypeScript', 'MySQL', 'Sequelize', 'Tailwind CSS', 'next-intl', 'Zod', 'Cloudinary'],
  },
  {
    id: 'vitalsync',
    name: 'VitalSync',
    summary: 'A clinic app where patients book blood tests and doctor visits, then read their results online.',
    team: 'Solo project',
    cover: '/art/cover-vitalsync.webp',
    shot: '/shots/vitalsync.webp',
    shotAlt: 'The VitalSync home page next to an example blood test with values marked in range, slightly out and out of range.',
    live: null, // paste the website link here and a “Visit website” button appears
    code: null,
    work: [
      'Each result is marked green, yellow or red against its reference range, and subscribers can compare results over time.',
      'Separate areas for patients, doctors and the admin, with the role checked again on every action.',
      'A doctor can’t be booked twice for the same time: the database itself refuses it.',
      'Every time staff open a health record it is written to an access log.',
    ],
    tech: ['Next.js', 'React', 'TypeScript', 'MySQL', 'Sequelize', 'Tailwind CSS', 'next-intl', 'Zod', 'Docker'],
  },
  {
    id: 'merimonga',
    name: 'Freight Forward Merimonga',
    summary: 'A freight platform: customers send shipments, workers load containers and drivers deliver them.',
    team: 'Team project. I built the admin dashboard, its API and the worker panel.',
    cover: '/art/cover-freight.webp',
    shot: '/shots/freight.webp',
    shotAlt: 'The customer site of the freight platform, showing a 3D truck in front of a container port.',
    shotNote: 'The customer site, built by a teammate. My part is the dashboard behind it.',
    live: null, // paste the website link here and a “Visit website” button appears
    code: null,
    work: [
      'Admin dashboard to manage companies, drivers, workers, customers and orders.',
      'Worker panel where packages are dragged into containers, then given to a company or a driver.',
      'Orders can be filtered by route, and containers can fill themselves with matching packages.',
      'Shipments too big for one 20 ft container are split automatically.',
    ],
    tech: ['React', 'Vite', 'Node.js', 'Express', 'MySQL', 'Sequelize', 'JWT', 'Tailwind CSS', 'dnd-kit'],
  },
]

export const skills = [
  { group: 'Frontend', items: ['React', 'Next.js', 'TypeScript', 'JavaScript', 'Tailwind CSS', 'Bootstrap', 'HTML', 'CSS', 'Vite', 'React Router'] },
  { group: 'Backend', items: ['Node.js', 'Express', 'REST APIs', 'Server Actions', 'Zod', 'Nodemailer', 'Stripe', 'Cloudinary'] },
  { group: 'Databases', items: ['MySQL', 'Sequelize', 'Schema design', 'Transactions', 'MongoDB (basics)'] },
  { group: 'Security', items: ['JWT', 'Sessions', 'Password hashing', 'Role-based access', 'Rate limiting'] },
  { group: 'Tools', items: ['Git', 'GitHub', 'Docker', 'Postman', 'MySQL Workbench', 'npm', 'Linux (Ubuntu)'] },
  { group: 'Languages', items: ['Albanian (native)', 'English (fluent)'] },
]

export const experience = [
  {
    role: 'Customer Service Representative',
    company: 'Teleperformance Albania',
    when: 'May 2025 to now',
    points: [
      'In the top 1% of the team since October 2025.',
      'Solve customer problems from start to finish, and explain the answer clearly to people who aren’t technical.',
      'Hear every day where users get stuck, which shapes how I design screens and error messages.',
    ],
  },
]

export const education = [
  { title: 'Bachelor’s degree, Information and Communication Technology', school: 'University of Tirana' },
  { title: 'High school diploma', school: 'Ismail Qemali, Tirana' },
]

export const about = {
  intro: 'I build complete web apps: the screens people use, the API behind them and the database underneath.',
  text: [
    'Most of my work is in React, Next.js, Node.js and MySQL. I like the parts users never see but always feel, such as a checkout that can’t sell the same bottle twice or a booking that can’t clash.',
    'I also work in customer service, where I’m in the top 1% of my team. Listening to people every day taught me to write clear screens and honest error messages.',
  ],
  facts: [
    { label: 'Based in', value: 'Tirana, Albania' },
    { label: 'Studied', value: 'Information and Communication Technology' },
    { label: 'Speaks', value: 'Albanian and English' },
    { label: 'Looking for', value: 'A junior full-stack role' },
  ],
}
