"""Builds data/paper_abstracts.csv (60 synthetic papers). Run once: python make_dataset.py"""
import random
import pandas as pd

random.seed(7)

T = {
"cv": [
("Lightweight Object Detection for Drone Footage", "Detecting small objects in drone video is hard because of low resolution.", "We propose a compact convolutional detector with multi-scale feature fusion.", "It improves accuracy on a drone benchmark and runs in real time on embedded hardware."),
("Self-Supervised Pretraining for Satellite Images", "Labeled satellite images are scarce and costly to produce.", "We pretrain a vision transformer with contrastive learning on unlabeled image tiles.", "Fine-tuning with few labels beats training from scratch on land-cover classification."),
("Surface Defect Detection on Assembly Lines", "Manual visual inspection of manufactured parts is slow and inconsistent.", "We train an image classifier with data augmentation to spot scratches and cracks.", "The system flags defects with high recall and shortens inspection time on a pilot line."),
("Face Mask Compliance Monitoring", "Public spaces needed automatic checks for mask wearing.", "We build a face detection and classification pipeline using a small convolutional network.", "Accuracy stays stable under varied lighting and partial occlusion."),
("Image Super-Resolution with Diffusion Models", "Upscaling blurry photos often produces unrealistic textures.", "We condition a diffusion model on the low-resolution input and sample in few steps.", "Outputs look sharper to human raters than those of earlier GAN-based methods."),
("Crop Disease Recognition from Leaf Photos", "Farmers need quick diagnosis of plant diseases from phone photos.", "We fine-tune a pretrained image network on a leaf image collection with field backgrounds.", "The model separates healthy and diseased leaves across several crop types."),
("Video Action Recognition with Temporal Transformers", "Recognizing human actions in video requires modeling long time spans.", "We introduce a transformer that attends over sparsely sampled frames.", "It reaches strong accuracy on standard action datasets with lower compute cost."),
("Depth Estimation from a Single Camera", "Depth sensors are expensive, while ordinary cameras are everywhere.", "We train a network to predict depth maps from single images using self-supervision.", "Predicted depth is accurate enough for indoor obstacle avoidance tests."),
("Traffic Sign Recognition under Bad Weather", "Rain and fog reduce the visibility of road signs for vehicle cameras.", "We augment training images with synthetic weather effects and train a classifier.", "Recognition accuracy in rain and fog rises compared with training on clear images."),
],
"nlp": [
("Sentiment Analysis of Code-Mixed Social Media Text", "Posts that mix two languages confuse standard sentiment models.", "We fine-tune a multilingual language model on a labeled code-mixed corpus.", "It beats monolingual baselines on positive, negative and neutral classification."),
("Machine Translation for Low-Resource Languages", "Many languages have very little parallel text for training translation systems.", "We use back-translation and transfer learning from related high-resource languages.", "Translation quality scores improve over a baseline trained only on the small corpus."),
("Retrieval-Augmented Question Answering", "Language models often answer questions with facts that are wrong or outdated.", "We combine a dense passage retriever with a generator that reads retrieved text.", "Answers become more accurate and can be traced back to source passages."),
("Summarizing Legal Judgments", "Court judgments are long and hard for non-experts to read.", "We fine-tune a sequence-to-sequence model to produce short structured summaries.", "Lawyers rated the summaries as accurate and useful in a small study."),
("Named Entity Recognition for Job Postings", "Extracting skills and job titles from postings helps match candidates to roles.", "We train a token classification model with weak labels from a skills dictionary.", "The model finds skills with high precision on a manually checked sample."),
("Detecting Toxic Comments in Online Forums", "Moderators cannot read every comment posted on busy forums.", "We train a text classifier with focal loss to handle rare toxic examples.", "Recall on toxic comments improves without many extra false alarms."),
("Text Simplification for Language Learners", "Complex sentences make reading hard for people learning a new language.", "We fine-tune a language model on pairs of original and simplified sentences.", "Readers understood simplified text better in a comprehension test."),
("Few-Shot Prompting for Text Classification", "Collecting labeled text for every new task is expensive.", "We study prompt wording and example selection for large language models.", "Carefully chosen examples give consistent gains over random examples."),
("Keyword Extraction from Scientific Text", "Papers often lack good keywords for search and indexing.", "We compare graph-based and neural methods for extracting key phrases from abstracts.", "The neural method finds more author-assigned keywords."),
],
"health": [
("Pneumonia Detection from Chest X-Rays", "Radiologists are overloaded and reading chest images takes time.", "We train a deep network to flag pneumonia on a public de-identified X-ray set.", "The model reaches high sensitivity and can help prioritize urgent cases."),
("Diabetic Retinopathy Screening with Deep Learning", "Eye screening is hard to access in rural clinics.", "We classify retinal photographs into severity grades with a convolutional network.", "Agreement with specialist grades is high on a held-out test set."),
("Early Sepsis Prediction in Intensive Care", "Sepsis needs fast treatment but is hard to spot early.", "We build a gradient boosting model on vital signs and lab values from hospital records.", "The model raises alerts hours earlier than standard scoring rules."),
("Predicting Hospital Readmission", "Hospitals want to know which patients may return within thirty days.", "We train interpretable models on discharge data with demographic features removed.", "The model ranks risk well and shows which factors drive predictions."),
("Skin Lesion Classification on Mobile Devices", "Skin checks are limited by the number of dermatologists.", "We compress an image classifier so it runs on a phone and test it on lesion photos.", "Accuracy drops only slightly after compression while inference becomes much faster."),
("Wearable Sensor Anomaly Detection for Heart Health", "Smartwatches record heart rate all day but irregular patterns are easy to miss.", "We apply an autoencoder to detect unusual heart-rate sequences.", "The method detects simulated irregular rhythms with few false alarms."),
("Brain Tumor Segmentation in MRI Scans", "Outlining tumors by hand on MRI is slow.", "We use a 3D U-Net with attention to segment tumor regions.", "Overlap with expert outlines is high on a public challenge dataset."),
("Drug-Drug Interaction Prediction with Graph Networks", "Patients taking several medicines risk harmful interactions.", "We model drugs as molecular graphs and predict interactions with a graph neural network.", "The model finds known interactions and suggests new ones for review."),
("Clinical Note Summarization for Doctors", "Doctors spend long hours reading patient notes.", "We fine-tune a language model to summarize synthetic clinical notes.", "Summaries kept the key diagnoses and medicines in expert review."),
],
"cyber": [
("Phishing URL Detection with Machine Learning", "Phishing sites copy real brands to steal passwords.", "We extract features from URLs and train a random forest classifier.", "The classifier detects most phishing links with a low false positive rate."),
("Network Intrusion Detection using Deep Learning", "Attacks on company networks change faster than fixed rules.", "We train a recurrent network on network flow records to separate normal and attack traffic.", "It detects several attack types on a public benchmark."),
("Android Malware Classification from App Behavior", "Malicious apps hide among thousands of normal apps.", "We use permissions and API calls as features for a gradient boosting model.", "The model identifies malware families with high accuracy."),
("Adversarial Attacks on Spam Filters", "Spammers change wording to slip past text filters.", "We craft small text changes that fool a classifier and then retrain with those examples.", "Adversarial training makes the filter harder to evade."),
("Log Anomaly Detection in Cloud Systems", "Server logs are huge and attacks hide in them.", "We learn normal log sequences with a language model and flag unusual ones.", "The method finds injected anomalies with few false alarms."),
("Ransomware Early Warning from File Activity", "Ransomware encrypts files quickly, leaving little time to react.", "We monitor file operation patterns and classify them in sliding windows.", "Most ransomware samples are flagged before many files are lost."),
("IoT Botnet Traffic Detection", "Poorly secured smart devices can be hijacked into botnets.", "We compare lightweight classifiers on traffic captured from infected devices.", "A small decision tree model gives good accuracy at low cost on small devices."),
("Deepfake Voice Detection for Fraud Prevention", "Cloned voices are used in phone scams.", "We train a classifier on spectrogram features to separate real from synthetic speech.", "The detector generalizes to some unseen voice cloning tools."),
("Password Strength Estimation with Neural Networks", "Simple strength meters miss common password patterns.", "We train a model on leaked-password statistics to estimate guessability.", "Its estimates match real cracking times better than rule-based meters."),
],
"robot": [
("Learning Robotic Grasping from Few Demonstrations", "Robot arms struggle to pick up unfamiliar objects.", "We train a grasp policy from a small set of human demonstrations.", "The robot grasps new objects with a higher success rate than a baseline."),
("Visual SLAM for Indoor Mobile Robots", "Robots need a map of rooms while tracking their own position.", "We improve a visual SLAM pipeline with loop closure on a low-cost camera.", "Map drift is reduced in long indoor runs."),
("Reinforcement Learning for Legged Robot Locomotion", "Walking on rough ground is hard to program by hand.", "We train a walking policy in simulation with randomized terrain.", "The policy handles slopes and steps on a real quadruped robot."),
("Multi-Robot Path Planning in Warehouses", "Many robots sharing narrow aisles can block each other.", "We propose a decentralized planner that avoids collisions and deadlocks.", "Simulations show shorter delivery times than a central baseline."),
("Human-Robot Object Handover", "Handing objects between people and robots must feel natural and safe.", "We predict human hand motion and adjust robot timing and position.", "Participants found the handovers smoother in a small user study."),
("Obstacle Avoidance for Quadcopters", "Small drones must avoid obstacles using limited onboard computing.", "We combine a depth camera with a fast reactive planner.", "The drone flies through cluttered test rooms without collisions."),
("Soft Gripper Control for Fragile Items", "Rigid grippers can crush delicate items such as fruit.", "We control a soft pneumatic gripper using pressure feedback.", "Fruit is picked with little damage in lab trials."),
("Automatic Robot Arm Calibration", "Small errors in robot arm geometry reduce precision.", "We estimate calibration parameters from camera observations of the end effector.", "Positioning error falls by a large margin after calibration."),
("Sim-to-Real Transfer for Robot Manipulation", "Policies learned in simulation often fail on real robots.", "We use domain randomization and a short real-world fine-tuning stage.", "Task success on the real robot nearly matches simulation."),
],
"rec": [
("Cold-Start Recommendation with Content Features", "New users and items have no interaction history.", "We combine item text and image features with collaborative filtering.", "Recommendations for new items improve on a movie dataset."),
("Session-Based Music Recommendation", "Listeners often are not logged in, so only the current session is known.", "We model the session as a sequence with a recurrent network.", "The next-song prediction accuracy increases over popularity baselines."),
("Fairness in News Recommendation", "Recommenders can show users only a narrow set of viewpoints.", "We add a diversity-aware re-ranking step to a news recommender.", "Users see more varied sources with a small drop in click prediction."),
("Explainable Recommendations with Review Text", "Users trust recommendations more when reasons are shown.", "We generate short explanations from user reviews alongside each recommendation.", "Participants rated the explanations as helpful in a user study."),
("Knowledge Graph Embeddings for Recommendation", "Interaction data alone ignores facts about items.", "We add a knowledge graph of item attributes into the recommender.", "Accuracy improves, especially for users with few interactions."),
("Contextual Bandits for Online Advertising", "Ad systems must balance showing proven ads and testing new ones.", "We apply a contextual bandit algorithm to select ads.", "Click-through rate rises in a simulated ad environment."),
("Product Bundle Recommendation in E-commerce", "Shoppers often buy items together, but recommenders suggest items one by one.", "We build a model that predicts compatible product bundles.", "Bundles suggested are more often purchased together in offline tests."),
("Course Recommendation for Online Learners", "Learners get lost among thousands of online courses.", "We recommend courses using past enrollments and stated learning goals.", "Course completion predictions improve over a popularity baseline."),
("Reducing Popularity Bias in Collaborative Filtering", "Popular items dominate recommendation lists.", "We add a regularization term that rewards recommending less popular items.", "Long-tail coverage rises while accuracy stays close to the baseline."),
],
"other": [
("Quantum Error Correction with Surface Codes", "Quantum bits lose information quickly through noise.", "We analyze surface code thresholds under realistic error models.", "Results show how many physical qubits are needed for stable logical qubits."),
("Soil Nutrient Mapping with Spectral Sensing", "Farmers need cheap ways to measure soil nutrients.", "We relate near-infrared soil readings to laboratory nutrient tests.", "Nitrogen levels can be estimated with moderate error."),
("Blockchain-Based Supply Chain Traceability", "Food supply chains lack a shared, tamper-proof record.", "We design a ledger system that records each handling step.", "A prototype tracks produce from farm to shop with low delay."),
("Electrolyte Design for Solid-State Batteries", "Liquid electrolytes in batteries can catch fire.", "We test ceramic electrolytes for ion conductivity at room temperature.", "One composition shows promising conductivity and stability."),
("Adaptive Traffic Signal Timing in Cities", "Fixed signal timings cause long queues at busy junctions.", "We optimize green times using real-time vehicle counts.", "Average waiting time at simulated junctions falls noticeably."),
("Detecting Exoplanet Transits in Telescope Data", "Small dips in star brightness may reveal orbiting planets.", "We apply a signal filtering method to light curves from space telescopes.", "The method recovers known planets and proposes new candidates."),
],
}

venues = ["IEEE Access", "NeurIPS Workshop", "ACL Findings", "Journal of Applied AI", "ICML Workshop", "Procedia Computer Science"]
rows = []
for topic, items in T.items():
    for title, a, b, c in items:
        rows.append({"title": title, "abstract": f"{a} {b} {c}"})
random.shuffle(rows)

kw_pool = ["deep learning", "machine learning", "neural networks", "dataset", "evaluation", "benchmark"]
for i, r in enumerate(rows, start=1):
    r["paper_id"] = f"P{i:03d}"
    r["year"] = random.choice(range(2019, 2026))
    r["venue"] = random.choice(venues)
    r["keywords"] = "" if i % 6 == 0 else ", ".join(random.sample(kw_pool, 3))

# one very long abstract (edge case: long input)
rows[10]["abstract"] = " ".join([rows[10]["abstract"]] * 30)

df = pd.DataFrame(rows)[["paper_id", "title", "year", "venue", "abstract", "keywords"]]
df.to_csv("data/paper_abstracts.csv", index=False)
print(len(df), "rows written")
