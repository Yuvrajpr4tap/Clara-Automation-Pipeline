import subprocess

print("\n🚀 Running Demo Pipeline...\n")

subprocess.run(["python", "scripts/run_demo_pipeline.py"])

print("\n🚀 Running Onboarding Pipeline...\n")

subprocess.run(["python", "scripts/run_onboarding_pipeline.py"])

print("\n✅ All pipelines finished.\n")