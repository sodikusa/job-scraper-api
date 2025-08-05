from dataclasses import dataclass

@dataclass
class JobPost:
    title: str
    link: str
    summary: str
    published: str
    author: str
    location: str = ""
    description: str = ""
    skills: str = ""
