# Course Architect dataset: 5 tracks. Original module/lesson structure.
# (track slug, title, tagline, [(module title, [(lesson title, minutes, free)])])

COURSES = [
 ("ai-engineering","AI Engineering","From one model call to production agents.", [
  ("Start here: the AI engineering map",[
   ("What AI engineering actually is",7,True),
   ("The modern AI stack at a glance",10,True),
   ("One model call, end to end",10,True)]),
  ("Embeddings and retrieval",[
   ("From raw data to vectors",9,True),
   ("Vector embeddings and semantic space",5,True),
   ("Choosing a vector store",6,False),
   ("Vector compression",6,False),
   ("Compression and quantization",5,False),
   ("Vector search mechanics",8,False),
   ("Indexing at scale",5,False),
   ("From query to result",6,False),
   ("Inside a vector database",7,False)]),
  ("LLM foundations",[
   ("What a large language model does",2,True),
   ("How LLMs learn and generate",9,False),
   ("Text generation step by step",7,False),
   ("Making a model useful",8,False),
   ("Retrieval-augmented generation",6,False)]),
  ("LLM internals",[
   ("Positional embeddings",4,False),
   ("Attention, head by head",6,False),
   ("The transformer block",7,False),
   ("KV cache and why it matters",7,False),
   ("What attention actually changes",5,False)]),
  ("Transformer walkthrough",[
   ("Masked attention",5,True),
   ("Multi-head attention",5,True),
   ("Tracing tensor shapes",5,False)]),
  ("LLM optimizations",[
   ("Paged attention",5,False),
   ("Mixture of experts",6,False),
   ("FlashAttention",6,False),
   ("Working a KV-cache allocation",5,False)]),
  ("Model tradeoffs",[
   ("Quantization in practice",8,False),
   ("Sparse attention patterns",8,False),
   ("Teaching a smaller model",7,False),
   ("Speculative decoding",9,False),
   ("Match the optimization to the bottleneck",6,False)]),
  ("Reasoning and verification",[
   ("Reasoning models and RLHF",10,False),
   ("Chain of thought",6,False),
   ("Tool use in LLMs",6,False),
   ("Tree of thought",6,False),
   ("Diagnosing reasoning failures",5,False)]),
  ("MCP and agents",[
   ("Context engineering",11,False),
   ("The agent loop",11,False),
   ("Model Context Protocol",11,False),
   ("Building a checkable agent plan",5,False)]),
 ]),
 ("ai-research","AI Research","From math foundations to the frontier papers.", [
  ("Mathematical foundations",[("Linear algebra for ML",15,True),("Probability and information theory",18,True),("Optimization basics",12,False)]),
  ("Classical ML",[("Regression and classification",12,False),("Bias-variance and generalization",10,False),("Kernels and SVMs",10,False)]),
  ("Neural networks",[("Backprop from first principles",14,False),("CNNs for vision",12,False),("RNNs and sequence models",12,False)]),
  ("Language models",[("From n-grams to transformers",16,False),("Scaling laws",12,False),("Emergence and capability jumps",10,False)]),
  ("Alignment and RL",[("RLHF pipeline",14,False),("Constitutional methods",10,False),("Reward hacking and evals",10,False)]),
  ("Frontier topics",[("Multimodality",12,False),("Efficient architectures (MoE, SSM)",12,False),("Test-time compute and reasoning",10,False)]),
 ]),
 ("system-design","System Design In Depth","Distributed systems for ML and agent workloads.", [
  ("Foundations",[("Latency, throughput, tail latency",10,True),("Caching layers",12,False),("Load balancing",10,False)]),
  ("Storage",[("Object stores and data lakes",12,False),("Stream processing",14,False),("Feature stores",10,False)]),
  ("Training systems",[("Data parallelism",12,False),("Model and pipeline parallelism",14,False),("Checkpointing and fault tolerance",10,False)]),
  ("Inference systems",[("Batching strategies",12,False),("KV-cache management",12,False),("Speculative and parallel decoding",10,False)]),
  ("Agent systems",[("Tool servers and sandboxing",12,False),("Orchestration patterns",12,False),("Observability for agents",10,False)]),
  ("Reliability",[("Eval pipelines in CI",12,False),("Fallbacks and graceful degradation",10,False),("Cost control",10,False)]),
 ]),
 ("inference-engineering","Inference Engineering","Make models fast, cheap, and reliable in production.", [
  ("Latency anatomy",[("Prefill vs decode",10,True),("Time to first token",8,True),("Tokens per second",8,False)]),
  ("Memory",[("KV cache math",12,False),("PagedAttention and vLLM",14,False),("Quantization schemes",12,False)]),
  ("Batching",[("Continuous batching",12,False),("Chunked prefill",10,False),("Prefix caching",10,False)]),
  ("Acceleration",[("Speculative decoding",12,False),("FlashAttention internals",12,False),("Compiler stacks (TensorRT-LLM, SGLang)",14,False)]),
  ("Serving design",[("Routing and model cascades",10,False),("Rate limits and queues",10,False),("Multi-LoRA serving",10,False)]),
  ("Measurement",[("Benchmarking honestly",12,False),("Cost per token",10,False),("SLOs for LLM apps",10,False)]),
 ]),
 ("ml-math","Machine Learning Mathematics","The math you need, in the order you need it.", [
  ("Linear algebra",[("Vectors, matrices, tensors",10,True),("Eigenvalues and SVD",12,True),("Matrix calculus",12,False)]),
  ("Probability",[("Distributions and sampling",12,True),("Bayes' rule and inference",12,False),("Information theory",10,False)]),
  ("Optimization",[("Gradient descent variants",12,False),("Convexity",10,False),("Second-order methods",10,False)]),
  ("Learning theory",[("Generalization bounds",12,False),("PAC learning",10,False),("Double descent",10,False)]),
  ("Deep learning math",[("Backprop as chain rule",12,False),("Attention as a bilinear form",10,False),("Normalization and stability",10,False)]),
  ("LLM-relevant math",[("Scaling laws empirics",10,False),("Softmax and log-sum-exp tricks",8,False),("RoPE and position encodings",10,False)]),
 ]),
]
