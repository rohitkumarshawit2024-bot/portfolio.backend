import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_backend.settings')
django.setup()

from api.models import Project

projects_data = [
    {
        "title": "Neon Nexus",
        "description": "A futuristic cyberpunk-themed social network for VR enthusiasts. Features real-time spatial audio and 3D avatar customization.",
        "image_url": "https://images.unsplash.com/photo-1550745165-9bc0b252726f?w=800&q=80",
        "live_demo_url": "https://example.com/neon-nexus",
        "github_url": "https://github.com/example/neon-nexus",
        "tech_stack": "React, Three.js, Node.js, WebRTC"
    },
    {
        "title": "Quantum Flow",
        "description": "An AI-powered task management tool with predictive scheduling and beautifully animated data visualizations.",
        "image_url": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=800&q=80",
        "live_demo_url": "https://example.com/quantum-flow",
        "github_url": "https://github.com/example/quantum-flow",
        "tech_stack": "Vue, GSAP, Python, PyTorch"
    },
    {
        "title": "Holo Commerce",
        "description": "Next-generation e-commerce platform allowing users to view products in augmented reality before purchasing.",
        "image_url": "https://images.unsplash.com/photo-1614729939124-032f0b5609ce?w=800&q=80",
        "live_demo_url": "https://example.com/holo-commerce",
        "github_url": "https://github.com/example/holo-commerce",
        "tech_stack": "Next.js, Framer Motion, Django, Stripe"
    },
    {
        "title": "Echo Protocol",
        "description": "Decentralized messaging protocol built on Web3 technologies with end-to-end encryption and a sleek glassmorphic UI.",
        "image_url": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=800&q=80",
        "live_demo_url": "https://example.com/echo-protocol",
        "github_url": "https://github.com/example/echo-protocol",
        "tech_stack": "React Native, Solidity, Tailwind CSS, IPFS"
    }
]

def load():
    Project.objects.all().delete()
    for item in projects_data:
        Project.objects.create(**item)
    print("Projects loaded successfully!")

if __name__ == '__main__':
    load()
