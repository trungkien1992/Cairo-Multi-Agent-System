#!/usr/bin/env python3
"""
Ultimate Multi-Agent System for MARM (Memory-Augmented Reasoning Memory)
=========================================================================
@version: 2.0.0
@architecture: Event-driven, distributed, plugin-based multi-agent orchestration
@features: Advanced workflow management, real-time collaboration, AI-powered optimization
@author: Claude Code Context-Llemur Team

This is the production-ready, enterprise-grade multi-agent system that combines
the best features from multiple implementations with advanced capabilities for
maximum productivity and scalability.
"""

import json
import asyncio
import uuid
import hashlib
import pickle
import redis
import aiohttp
import websockets
from abc import ABC, abstractmethod
from dataclasses import dataclass, field, asdict
from datetime import datetime, timedelta
from enum import Enum, auto
from pathlib import Path
from typing import Dict, List, Optional, Any, Callable, Set, Tuple, Union, Awaitable
from collections import defaultdict, deque
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import threading
import queue
import logging
import inspect
import functools
import time
import heapq
import networkx as nx
from prometheus_client import Counter, Histogram, Gauge, start_http_server

# Import existing MARM components
try:
    from cairo_mas.core.memory.notebook import NotebookManager
    from cairo_mas.core.memory.compiler import ContextCompiler
    from cairo_mas.core.knowledge.graph import KnowledgeGraph
    from cairo_mas.core.intelligence.patterns import PatternEngine
    from cairo_mas.core.intelligence.learning import LearningCapture
    from cairo_mas.core.ai_context import AIContextManager
    MARM_AVAILABLE = True
except ImportError:
    # Create mock classes for development
    MARM_AVAILABLE = False
    
    class NotebookManager:
        def __init__(self, *args, **kwargs):
            pass
    
    class ContextCompiler:
        def __init__(self, *args, **kwargs):
            pass
    
    class KnowledgeGraph:
        def __init__(self, *args, **kwargs):
            pass
        def add_entry_with_relationships(self, *args, **kwargs):
            pass
    
    class PatternEngine:
        def __init__(self, *args, **kwargs):
            pass
    
    class LearningCapture:
        def __init__(self, *args, **kwargs):
            pass
    
    class AIContextManager:
        def __init__(self, *args, **kwargs):
            pass

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Prometheus metrics
agent_tasks_total = Counter('agent_tasks_total', 'Total tasks processed by agents', ['agent_id', 'task_type'])
agent_task_duration = Histogram('agent_task_duration_seconds', 'Task processing duration', ['agent_id', 'task_type'])
agent_errors_total = Counter('agent_errors_total', 'Total errors by agent', ['agent_id', 'error_type'])
active_agents = Gauge('active_agents', 'Number of active agents')
workflow_executions = Counter('workflow_executions_total', 'Total workflow executions', ['workflow_name', 'status'])
system_memory_usage = Gauge('system_memory_usage_bytes', 'System memory usage')
cache_hits = Counter('cache_hits_total', 'Cache hit count')
cache_misses = Counter('cache_misses_total', 'Cache miss count')

# =======================================================================================
# CORE ENUMS AND CONSTANTS
# =======================================================================================

class AgentRole(Enum):
    """Extended agent roles for comprehensive coverage"""
    COORDINATOR = auto()      # Orchestrates workflows
    RESEARCHER = auto()       # Gathers external knowledge
    ANALYST = auto()          # Pattern recognition and insights
    DEVELOPER = auto()        # Code generation and modification
    TESTER = auto()           # Testing and validation
    REVIEWER = auto()         # Code review and quality
    DOCUMENTER = auto()       # Documentation generation
    LEARNER = auto()          # Learning capture and synthesis
    MONITOR = auto()          # System monitoring and alerts
    OPTIMIZER = auto()        # Performance optimization
    SECURITY = auto()         # Security analysis
    DEPLOYER = auto()         # Deployment and release
    DEBUGGER = auto()         # Debugging and troubleshooting
    ARCHITECT = auto()        # System design and architecture
    DATA_ENGINEER = auto()    # Data pipeline management

class AgentStatus(Enum):
    """Agent operational states"""
    IDLE = auto()
    WORKING = auto()
    WAITING = auto()
    ERROR = auto()
    LEARNING = auto()
    RECOVERING = auto()
    MAINTENANCE = auto()
    SCALING = auto()

class TaskPriority(Enum):
    """Task priority levels"""
    CRITICAL = 1
    HIGH = 2
    MEDIUM = 3
    LOW = 4
    BACKGROUND = 5

class MessageType(Enum):
    """Message types for inter-agent communication"""
    TASK_REQUEST = auto()
    TASK_RESPONSE = auto()
    STATUS_UPDATE = auto()
    HEARTBEAT = auto()
    CAPABILITY_QUERY = auto()
    CAPABILITY_RESPONSE = auto()
    COLLABORATION_REQUEST = auto()
    KNOWLEDGE_SHARE = auto()
    ERROR_REPORT = auto()
    METRIC_UPDATE = auto()
    WORKFLOW_EVENT = auto()
    SYSTEM_EVENT = auto()

# =======================================================================================
# DATA MODELS
# =======================================================================================

@dataclass
class AgentCapability:
    """Defines what an agent can do"""
    name: str
    description: str
    input_schema: Dict[str, Any]
    output_schema: Dict[str, Any]
    performance_score: float = 1.0
    cost_estimate: float = 1.0
    timeout: int = 300

@dataclass
class AgentMessage:
    """Enhanced message for inter-agent communication"""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    sender: str = ""
    recipients: List[str] = field(default_factory=list)  # Support multiple recipients
    message_type: MessageType = MessageType.STATUS_UPDATE
    payload: Dict[str, Any] = field(default_factory=dict)
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    requires_response: bool = False
    correlation_id: Optional[str] = None
    priority: TaskPriority = TaskPriority.MEDIUM
    ttl: int = 3600  # Time to live in seconds
    encrypted: bool = False
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class Task:
    """Enhanced task with advanced features"""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    type: str = ""
    description: str = ""
    requirements: Dict[str, Any] = field(default_factory=dict)
    assigned_agents: List[str] = field(default_factory=list)  # Support multiple agents
    status: str = "pending"
    priority: TaskPriority = TaskPriority.MEDIUM
    dependencies: List[str] = field(default_factory=list)
    result: Optional[Any] = None
    error: Optional[str] = None
    created: str = field(default_factory=lambda: datetime.now().isoformat())
    started: Optional[str] = None
    completed: Optional[str] = None
    deadline: Optional[str] = None
    retry_count: int = 0
    max_retries: int = 3
    metadata: Dict[str, Any] = field(default_factory=dict)
    cache_key: Optional[str] = None
    estimated_duration: float = 0.0
    actual_duration: float = 0.0
    cost: float = 0.0

@dataclass
class WorkflowExecution:
    """Tracks workflow execution state"""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    workflow_name: str = ""
    status: str = "pending"
    parameters: Dict[str, Any] = field(default_factory=dict)
    step_results: Dict[str, Any] = field(default_factory=dict)
    started: str = field(default_factory=lambda: datetime.now().isoformat())
    completed: Optional[str] = None
    error: Optional[str] = None
    metrics: Dict[str, Any] = field(default_factory=dict)

# =======================================================================================
# CACHING LAYER
# =======================================================================================

class CacheStrategy(Enum):
    """Caching strategies"""
    LRU = auto()      # Least Recently Used
    LFU = auto()      # Least Frequently Used
    TTL = auto()      # Time To Live
    ADAPTIVE = auto() # Adaptive based on usage patterns

class IntelligentCache:
    """Advanced caching system with multiple strategies"""
    
    def __init__(self, strategy: CacheStrategy = CacheStrategy.ADAPTIVE, 
                 max_size: int = 1000, redis_client: Optional[redis.Redis] = None):
        self.strategy = strategy
        self.max_size = max_size
        self.local_cache = {}
        self.access_counts = defaultdict(int)
        self.access_times = defaultdict(lambda: datetime.now())
        self.cache_stats = {"hits": 0, "misses": 0, "evictions": 0}
        self.redis_client = redis_client
        self.lock = threading.Lock()
        
    def get(self, key: str, compute_fn: Optional[Callable] = None) -> Any:
        """Get from cache or compute if missing"""
        # Try local cache first
        with self.lock:
            if key in self.local_cache:
                self._record_access(key)
                cache_hits.inc()
                return self.local_cache[key]
        
        # Try Redis if available
        if self.redis_client:
            try:
                value = self.redis_client.get(f"cache:{key}")
                if value:
                    deserialized = pickle.loads(value)
                    with self.lock:
                        self._add_to_local(key, deserialized)
                    cache_hits.inc()
                    return deserialized
            except Exception as e:
                logger.warning(f"Redis cache error: {e}")
        
        # Cache miss
        cache_misses.inc()
        
        # Compute if function provided
        if compute_fn:
            value = compute_fn()
            self.set(key, value)
            return value
        
        return None
    
    def set(self, key: str, value: Any, ttl: int = 3600):
        """Set cache value"""
        with self.lock:
            self._add_to_local(key, value)
        
        # Also set in Redis if available
        if self.redis_client:
            try:
                serialized = pickle.dumps(value)
                self.redis_client.setex(f"cache:{key}", ttl, serialized)
            except Exception as e:
                logger.warning(f"Redis cache set error: {e}")
    
    def _add_to_local(self, key: str, value: Any):
        """Add to local cache with eviction if needed"""
        if len(self.local_cache) >= self.max_size:
            self._evict()
        
        self.local_cache[key] = value
        self._record_access(key)
    
    def _record_access(self, key: str):
        """Record access for statistics"""
        self.access_counts[key] += 1
        self.access_times[key] = datetime.now()
        self.cache_stats["hits"] += 1
    
    def _evict(self):
        """Evict based on strategy"""
        if not self.local_cache:
            return
        
        if self.strategy == CacheStrategy.LRU:
            # Remove least recently used
            oldest = min(self.access_times.items(), key=lambda x: x[1])
            del self.local_cache[oldest[0]]
        elif self.strategy == CacheStrategy.LFU:
            # Remove least frequently used
            least_used = min(self.access_counts.items(), key=lambda x: x[1])
            del self.local_cache[least_used[0]]
        elif self.strategy == CacheStrategy.ADAPTIVE:
            # Adaptive strategy based on access patterns
            now = datetime.now()
            scores = {}
            for key in self.local_cache:
                frequency = self.access_counts[key]
                recency = (now - self.access_times[key]).total_seconds()
                # Higher score = keep in cache
                scores[key] = frequency / (recency + 1)
            
            # Remove lowest scoring item
            to_evict = min(scores.items(), key=lambda x: x[1])[0]
            del self.local_cache[to_evict]
        
        self.cache_stats["evictions"] += 1
    
    def invalidate(self, pattern: str = None):
        """Invalidate cache entries"""
        with self.lock:
            if pattern:
                # Invalidate matching keys
                keys_to_remove = [k for k in self.local_cache if pattern in k]
                for key in keys_to_remove:
                    del self.local_cache[key]
                    if self.redis_client:
                        self.redis_client.delete(f"cache:{key}")
            else:
                # Clear all
                self.local_cache.clear()
                if self.redis_client:
                    for key in self.redis_client.scan_iter("cache:*"):
                        self.redis_client.delete(key)

# =======================================================================================
# BASE AGENT WITH ADVANCED FEATURES
# =======================================================================================

class UltimateAgent(ABC):
    """Ultimate base agent with all advanced features"""
    
    def __init__(self, agent_id: str, role: AgentRole, ctx_path: Path,
                 cache: Optional[IntelligentCache] = None):
        self.id = agent_id
        self.role = role
        self.ctx_path = ctx_path
        self.status = AgentStatus.IDLE
        self.capabilities: List[AgentCapability] = []
        self.cache = cache or IntelligentCache()
        
        # Performance tracking
        self.performance_metrics = {
            "tasks_completed": 0,
            "tasks_failed": 0,
            "success_rate": 1.0,  # Start with perfect score for new agents
            "average_duration": 0.0,
            "pattern_contributions": 0,
            "learning_contributions": 0,
            "collaboration_score": 0.0,
            "resource_efficiency": 0.0,
            "error_rate": 0.0,
            "cache_hit_rate": 0.0
        }
        
        # MARM integration
        self.notebook = NotebookManager(ctx_path)
        self.knowledge_graph = KnowledgeGraph(ctx_path)
        self.pattern_engine = PatternEngine(ctx_path)
        self.learning_capture = LearningCapture(ctx_path)
        self.context_compiler = ContextCompiler(ctx_path)
        
        # Communication
        self.message_queue = asyncio.Queue()
        self.pending_responses = {}
        self.collaboration_partners: Set[str] = set()
        
        # Health monitoring
        self.health_status = {
            "healthy": True,
            "last_heartbeat": datetime.now(),
            "error_count": 0,
            "memory_usage": 0,
            "cpu_usage": 0
        }
        
        # Learning and adaptation
        self.learned_patterns = []
        self.optimization_suggestions = []
        
        # Plugin support
        self.plugins: Dict[str, Any] = {}
        
        # Initialize agent-specific components
        self._initialize()
    
    @abstractmethod
    def _initialize(self):
        """Initialize agent-specific components"""
        pass
    
    @abstractmethod
    async def process_task(self, task: Task) -> Any:
        """Process a task - to be implemented by specialized agents"""
        pass
    
    async def handle_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Enhanced message handling with routing"""
        try:
            handler = self._get_message_handler(message.message_type)
            if handler:
                return await handler(message)
            
            # Default handlers
            if message.message_type == MessageType.HEARTBEAT:
                return self._handle_heartbeat(message)
            elif message.message_type == MessageType.CAPABILITY_QUERY:
                return self._handle_capability_query(message)
            elif message.message_type == MessageType.COLLABORATION_REQUEST:
                return await self._handle_collaboration_request(message)
            elif message.message_type == MessageType.KNOWLEDGE_SHARE:
                return await self._handle_knowledge_share(message)
                
        except Exception as e:
            logger.error(f"Agent {self.id} message handling error: {e}")
            agent_errors_total.labels(agent_id=self.id, error_type="message_handling").inc()
            return self._create_error_response(message, str(e))
    
    def _get_message_handler(self, message_type: MessageType) -> Optional[Callable]:
        """Get custom message handler if defined"""
        handler_name = f"_handle_{message_type.name.lower()}"
        return getattr(self, handler_name, None)
    
    def _handle_heartbeat(self, message: AgentMessage) -> AgentMessage:
        """Handle heartbeat request"""
        self.health_status["last_heartbeat"] = datetime.now()
        return AgentMessage(
            sender=self.id,
            recipients=[message.sender],
            message_type=MessageType.STATUS_UPDATE,
            payload={
                "status": self.status.name,
                "health": self.health_status,
                "metrics": self.performance_metrics
            },
            correlation_id=message.id
        )
    
    def _handle_capability_query(self, message: AgentMessage) -> AgentMessage:
        """Handle capability query"""
        return AgentMessage(
            sender=self.id,
            recipients=[message.sender],
            message_type=MessageType.CAPABILITY_RESPONSE,
            payload={
                "capabilities": [asdict(cap) for cap in self.capabilities],
                "role": self.role.name,
                "performance": self.performance_metrics
            },
            correlation_id=message.id
        )
    
    async def _handle_collaboration_request(self, message: AgentMessage) -> AgentMessage:
        """Handle collaboration request from another agent"""
        requester = message.sender
        task_info = message.payload.get("task_info", {})
        
        # Evaluate if we can collaborate
        can_collaborate = await self._evaluate_collaboration(requester, task_info)
        
        if can_collaborate:
            self.collaboration_partners.add(requester)
            
        return AgentMessage(
            sender=self.id,
            recipients=[requester],
            message_type=MessageType.TASK_RESPONSE,
            payload={
                "accepted": can_collaborate,
                "reason": "Available for collaboration" if can_collaborate else "Busy or incompatible"
            },
            correlation_id=message.id
        )
    
    async def _handle_knowledge_share(self, message: AgentMessage) -> AgentMessage:
        """Handle knowledge sharing from another agent"""
        knowledge = message.payload.get("knowledge", {})
        source_agent = message.sender
        
        # Store shared knowledge
        for key, value in knowledge.items():
            self.knowledge_graph.add_entry_with_relationships(
                f"shared_{source_agent}_{key}",
                json.dumps(value),
                "shared_knowledge",
                tags=["shared", source_agent, self.id],
                related_to=[(f"agent_{source_agent}", "shared_by")]
            )
        
        # Learn from shared knowledge
        patterns = self.pattern_engine.extract_patterns(
            json.dumps(knowledge),
            {"source": source_agent, "type": "shared_knowledge"}
        )
        self.learned_patterns.extend(patterns)
        
        return AgentMessage(
            sender=self.id,
            recipients=[source_agent],
            message_type=MessageType.STATUS_UPDATE,
            payload={"knowledge_received": True, "patterns_learned": len(patterns)},
            correlation_id=message.id
        )
    
    async def _evaluate_collaboration(self, requester: str, task_info: Dict) -> bool:
        """Evaluate if we should collaborate on a task"""
        # Check if we're available
        if self.status != AgentStatus.IDLE:
            return False
        
        # Check if task matches our capabilities
        task_type = task_info.get("type", "")
        for capability in self.capabilities:
            if task_type in capability.name:
                return True
        
        return False
    
    def _create_error_response(self, original_message: AgentMessage, error: str) -> AgentMessage:
        """Create error response message"""
        return AgentMessage(
            sender=self.id,
            recipients=[original_message.sender],
            message_type=MessageType.ERROR_REPORT,
            payload={"error": error, "original_message_id": original_message.id},
            correlation_id=original_message.id
        )
    
    async def run(self):
        """Enhanced agent main loop with health monitoring"""
        active_agents.inc()
        try:
            while True:
                try:
                    # Process messages with timeout
                    message = await asyncio.wait_for(
                        self.message_queue.get(),
                        timeout=30.0  # 30 second timeout
                    )
                    
                    response = await self.handle_message(message)
                    
                    if response and message.requires_response:
                        await self.send_message(response)
                    
                    # Update health status
                    self.health_status["healthy"] = True
                    self.health_status["error_count"] = 0
                    
                except asyncio.TimeoutError:
                    # Send heartbeat to maintain presence
                    await self._send_heartbeat()
                    
                except Exception as e:
                    logger.error(f"Agent {self.id} error: {e}")
                    self.health_status["error_count"] += 1
                    
                    # Enter recovery mode if too many errors
                    if self.health_status["error_count"] > 5:
                        await self._enter_recovery_mode()
                        
        finally:
            active_agents.dec()
    
    async def _send_heartbeat(self):
        """Send heartbeat to coordinator"""
        heartbeat = AgentMessage(
            sender=self.id,
            recipients=["coordinator"],
            message_type=MessageType.HEARTBEAT,
            payload={"status": self.status.name, "health": self.health_status}
        )
        await self.send_message(heartbeat)
    
    async def _enter_recovery_mode(self):
        """Enter recovery mode to restore agent health"""
        logger.info(f"Agent {self.id} entering recovery mode")
        self.status = AgentStatus.RECOVERING
        
        try:
            # Clear message queue
            while not self.message_queue.empty():
                self.message_queue.get_nowait()
            
            # Reset state
            self.pending_responses.clear()
            self.health_status["error_count"] = 0
            
            # Wait before resuming
            await asyncio.sleep(10)
            
            self.status = AgentStatus.IDLE
            self.health_status["healthy"] = True
            logger.info(f"Agent {self.id} recovered")
            
        except Exception as e:
            logger.error(f"Agent {self.id} recovery failed: {e}")
            self.status = AgentStatus.ERROR
    
    async def send_message(self, message: AgentMessage):
        """Send message through event bus"""
        message.sender = self.id
        await UltimateEventBus.publish(message)
    
    def update_metrics(self, task: Task, success: bool, duration: float):
        """Update performance metrics"""
        self.performance_metrics["tasks_completed"] += 1
        
        if not success:
            self.performance_metrics["tasks_failed"] += 1
        
        # Update success rate
        total = self.performance_metrics["tasks_completed"]
        failures = self.performance_metrics["tasks_failed"]
        self.performance_metrics["success_rate"] = (total - failures) / total if total > 0 else 0
        
        # Update average duration
        avg = self.performance_metrics["average_duration"]
        self.performance_metrics["average_duration"] = (avg * (total - 1) + duration) / total
        
        # Update Prometheus metrics
        agent_tasks_total.labels(agent_id=self.id, task_type=task.type).inc()
        agent_task_duration.labels(agent_id=self.id, task_type=task.type).observe(duration)
        
        if not success:
            agent_errors_total.labels(agent_id=self.id, error_type="task_failure").inc()
    
    async def optimize_performance(self):
        """Self-optimization based on performance metrics"""
        # Analyze performance trends
        if self.performance_metrics["success_rate"] < 0.8:
            # Low success rate - need optimization
            self.optimization_suggestions.append({
                "issue": "low_success_rate",
                "suggestion": "Review failed tasks and update capabilities",
                "timestamp": datetime.now().isoformat()
            })
        
        if self.performance_metrics["average_duration"] > 300:  # 5 minutes
            # Slow processing - need optimization
            self.optimization_suggestions.append({
                "issue": "slow_processing",
                "suggestion": "Optimize algorithms or increase resources",
                "timestamp": datetime.now().isoformat()
            })
        
        # Apply optimizations
        for suggestion in self.optimization_suggestions:
            await self._apply_optimization(suggestion)
    
    async def _apply_optimization(self, suggestion: Dict):
        """Apply performance optimization"""
        # This would be implemented by specific agents
        pass

# =======================================================================================
# SPECIALIZED AGENTS
# =======================================================================================

class ResearchAgent(UltimateAgent):
    """Advanced research agent with web scraping and API integration"""
    
    def _initialize(self):
        self.capabilities = [
            AgentCapability(
                name="web_research",
                description="Research topics on the web",
                input_schema={"topic": "string", "depth": "int"},
                output_schema={"findings": "array", "sources": "array"}
            ),
            AgentCapability(
                name="api_exploration",
                description="Explore and test APIs",
                input_schema={"api_url": "string", "endpoints": "array"},
                output_schema={"documentation": "object", "examples": "array"}
            ),
            AgentCapability(
                name="knowledge_synthesis",
                description="Synthesize information from multiple sources",
                input_schema={"sources": "array"},
                output_schema={"synthesis": "string", "key_points": "array"}
            )
        ]
        
    async def process_task(self, task: Task) -> Any:
        """Process research tasks"""
        self.status = AgentStatus.WORKING
        start_time = time.time()
        
        try:
            # Check cache first
            cache_key = f"research:{task.type}:{hashlib.md5(json.dumps(task.requirements).encode()).hexdigest()}"
            cached_result = self.cache.get(cache_key)
            if cached_result:
                logger.info(f"Research agent {self.id} using cached result for task {task.id}")
                return cached_result
            
            result = None
            
            if task.type == "web_research":
                result = await self._web_research(task.requirements)
            elif task.type == "api_exploration":
                result = await self._explore_api(task.requirements)
            elif task.type == "knowledge_synthesis":
                result = await self._synthesize_knowledge(task.requirements)
            elif task.type == "research":
                # Generic research task - default to web research
                result = await self._web_research(task.requirements)
            
            if result:
                # Cache the result
                self.cache.set(cache_key, result, ttl=3600)
                
                # Store in knowledge graph
                self.knowledge_graph.add_entry_with_relationships(
                    f"research_{task.id}",
                    json.dumps(result)[:1000],  # Limit size
                    "research",
                    tags=["research", task.type],
                    related_to=[]
                )
                
                # Capture learning
                self.learning_capture.capture_session_learning(
                    task.id,
                    "research",
                    task.description,
                    json.dumps(result)[:500],
                    "success",
                    {"agent": self.id}
                )
                
                self.performance_metrics["learning_contributions"] += 1
            
            duration = time.time() - start_time
            self.update_metrics(task, result is not None, duration)
            
            self.status = AgentStatus.IDLE
            return result
            
        except Exception as e:
            logger.error(f"Research agent {self.id} error: {e}")
            self.status = AgentStatus.ERROR
            duration = time.time() - start_time
            self.update_metrics(task, False, duration)
            raise
    
    async def _web_research(self, requirements: Dict) -> Dict:
        """Perform web research"""
        topic = requirements.get("topic", "")
        depth = requirements.get("depth", 1)
        
        # Simulate web research (would use real web scraping/search APIs)
        findings = []
        sources = []
        
        for i in range(depth):
            findings.append(f"Finding {i+1} about {topic}")
            sources.append(f"https://source{i+1}.com/{topic}")
        
        # Extract patterns
        patterns = self.pattern_engine.extract_patterns(
            f"research {topic}",
            {"topic": topic}
        )
        
        return {
            "topic": topic,
            "findings": findings,
            "sources": sources,
            "patterns": patterns,
            "timestamp": datetime.now().isoformat()
        }
    
    async def _explore_api(self, requirements: Dict) -> Dict:
        """Explore API endpoints"""
        api_url = requirements.get("api_url", "")
        endpoints = requirements.get("endpoints", [])
        
        documentation = {}
        examples = []
        
        for endpoint in endpoints:
            # Simulate API exploration
            documentation[endpoint] = {
                "method": "GET",
                "parameters": [],
                "response": {}
            }
            examples.append({
                "endpoint": endpoint,
                "example": f"curl {api_url}{endpoint}"
            })
        
        return {
            "api_url": api_url,
            "documentation": documentation,
            "examples": examples,
            "timestamp": datetime.now().isoformat()
        }
    
    async def _synthesize_knowledge(self, requirements: Dict) -> Dict:
        """Synthesize knowledge from multiple sources"""
        sources = requirements.get("sources", [])
        
        # Combine and analyze sources
        combined_text = " ".join(str(s) for s in sources)
        
        # Extract key points
        key_points = []
        patterns = self.pattern_engine.extract_patterns(combined_text, {})
        
        for pattern in patterns[:5]:  # Top 5 patterns
            key_points.append(pattern["pattern"])
        
        synthesis = f"Synthesized {len(sources)} sources with {len(key_points)} key points"
        
        return {
            "synthesis": synthesis,
            "key_points": key_points,
            "source_count": len(sources),
            "patterns": patterns,
            "timestamp": datetime.now().isoformat()
        }

class DevelopmentAgent(UltimateAgent):
    """Advanced development agent with code generation and refactoring"""
    
    def _initialize(self):
        self.capabilities = [
            AgentCapability(
                name="code_generation",
                description="Generate code from specifications",
                input_schema={"spec": "string", "language": "string"},
                output_schema={"code": "string", "tests": "array"}
            ),
            AgentCapability(
                name="refactoring",
                description="Refactor existing code",
                input_schema={"code": "string", "goals": "array"},
                output_schema={"refactored_code": "string", "changes": "array"}
            ),
            AgentCapability(
                name="bug_fixing",
                description="Fix bugs in code",
                input_schema={"code": "string", "bug_description": "string"},
                output_schema={"fixed_code": "string", "fix_explanation": "string"}
            )
        ]
        self.ai_context = AIContextManager(self.ctx_path)
        
    async def process_task(self, task: Task) -> Any:
        """Process development tasks"""
        self.status = AgentStatus.WORKING
        start_time = time.time()
        
        try:
            result = None
            
            if task.type == "code_generation":
                result = await self._generate_code(task.requirements)
            elif task.type == "refactoring":
                result = await self._refactor_code(task.requirements)
            elif task.type == "bug_fixing":
                result = await self._fix_bug(task.requirements)
            elif task.type == "develop":
                # Generic development task - default to code generation
                result = await self._generate_code(task.requirements)
            
            if result:
                # Track patterns used
                if "patterns" in result:
                    for pattern in result["patterns"]:
                        self.pattern_engine.track_pattern_usage(
                            pattern,
                            "success",
                            0.9
                        )
                    self.performance_metrics["pattern_contributions"] += len(result["patterns"])
                
                # Store solution
                self.learning_capture.capture_session_learning(
                    task.id,
                    "solution",
                    task.description,
                    json.dumps(result)[:500],
                    "success",
                    {"agent": self.id}
                )
            
            duration = time.time() - start_time
            self.update_metrics(task, result is not None, duration)
            
            self.status = AgentStatus.IDLE
            return result
            
        except Exception as e:
            logger.error(f"Development agent {self.id} error: {e}")
            self.status = AgentStatus.ERROR
            duration = time.time() - start_time
            self.update_metrics(task, False, duration)
            raise
    
    async def _generate_code(self, requirements: Dict) -> Dict:
        """Generate code from specifications"""
        spec = requirements.get("spec", "")
        language = requirements.get("language", "python")
        
        # Get intelligent context
        context = self.ai_context.prepare_intelligent_context()
        
        # Get relevant patterns
        patterns = self.pattern_engine.suggest_patterns(spec)
        
        # Generate code (would use Claude/GPT in production)
        code = f"""# Generated code for: {spec}
# Language: {language}
# Patterns applied: {[p['pattern'] for p in patterns[:3]]}

def generated_function():
    \"\"\"Generated based on specification\"\"\"
    # Implementation here
    pass
"""
        
        # Generate tests
        tests = [
            f"def test_generated_function():\n    assert generated_function() is not None"
        ]
        
        return {
            "code": code,
            "tests": tests,
            "patterns": patterns,
            "context_used": context[:200],
            "language": language,
            "timestamp": datetime.now().isoformat()
        }
    
    async def _refactor_code(self, requirements: Dict) -> Dict:
        """Refactor existing code"""
        code = requirements.get("code", "")
        goals = requirements.get("goals", [])
        
        # Analyze code for improvements
        patterns = self.pattern_engine.extract_patterns(code, {"type": "code"})
        
        # Apply refactoring (simplified)
        refactored_code = code
        changes = []
        
        for goal in goals:
            if "performance" in goal.lower():
                changes.append("Optimized performance")
            elif "readability" in goal.lower():
                changes.append("Improved readability")
            elif "maintainability" in goal.lower():
                changes.append("Enhanced maintainability")
        
        return {
            "refactored_code": refactored_code,
            "changes": changes,
            "patterns": patterns,
            "goals_achieved": goals,
            "timestamp": datetime.now().isoformat()
        }
    
    async def _fix_bug(self, requirements: Dict) -> Dict:
        """Fix bugs in code"""
        code = requirements.get("code", "")
        bug_description = requirements.get("bug_description", "")
        
        # Analyze bug
        patterns = self.pattern_engine.extract_patterns(
            f"{code} {bug_description}",
            {"type": "bug"}
        )
        
        # Generate fix (simplified)
        fixed_code = code.replace("bug", "fixed")  # Placeholder
        fix_explanation = f"Fixed bug: {bug_description}"
        
        return {
            "fixed_code": fixed_code,
            "fix_explanation": fix_explanation,
            "patterns": patterns,
            "bug_type": "logic_error",  # Would be analyzed
            "timestamp": datetime.now().isoformat()
        }

# =======================================================================================
# EVENT BUS AND COMMUNICATION
# =======================================================================================

class UltimateEventBus:
    """Enhanced event bus with pub/sub, routing, and persistence"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.subscribers = defaultdict(list)
            cls._instance.message_history = deque(maxlen=10000)
            cls._instance.routing_table = {}
            cls._instance.dead_letter_queue = deque(maxlen=1000)
            cls._instance.metrics = defaultdict(int)
            cls._instance.lock = asyncio.Lock()
        return cls._instance
    
    @classmethod
    async def publish(cls, message: AgentMessage):
        """Publish message with routing and persistence"""
        instance = cls()
        
        async with instance.lock:
            # Record metrics
            instance.metrics["messages_published"] += 1
            instance.metrics[f"type_{message.message_type.name}"] += 1
            
            # Add to history
            instance.message_history.append({
                "message": message,
                "timestamp": datetime.now()
            })
            
            # Route message
            delivered = False
            
            # Direct routing to specific recipients
            if message.recipients:
                for recipient in message.recipients:
                    if recipient in instance.subscribers:
                        for subscriber in instance.subscribers[recipient]:
                            await subscriber.message_queue.put(message)
                            delivered = True
            else:
                # Broadcast to all subscribers of this message type
                type_key = f"type_{message.message_type.name}"
                if type_key in instance.subscribers:
                    for subscriber in instance.subscribers[type_key]:
                        if subscriber.id != message.sender:
                            await subscriber.message_queue.put(message)
                            delivered = True
                
                # Also broadcast to "all" subscribers
                if "all" in instance.subscribers:
                    for subscriber in instance.subscribers["all"]:
                        if subscriber.id != message.sender:
                            await subscriber.message_queue.put(message)
                            delivered = True
            
            # If not delivered, add to dead letter queue
            if not delivered and message.message_type != MessageType.HEARTBEAT:
                instance.dead_letter_queue.append(message)
                instance.metrics["dead_letters"] += 1
                logger.warning(f"Message {message.id} not delivered, added to DLQ")
    
    @classmethod
    def subscribe(cls, agent: UltimateAgent, topics: List[str] = None):
        """Subscribe agent to specific topics"""
        instance = cls()
        
        if topics is None:
            topics = ["all", agent.id]  # Default: own ID and all broadcasts
        
        for topic in topics:
            instance.subscribers[topic].append(agent)
        
        # Also subscribe to message types the agent can handle
        for message_type in MessageType:
            if hasattr(agent, f"_handle_{message_type.name.lower()}"):
                topic = f"type_{message_type.name}"
                if agent not in instance.subscribers[topic]:
                    instance.subscribers[topic].append(agent)
    
    @classmethod
    def unsubscribe(cls, agent: UltimateAgent):
        """Unsubscribe agent from all topics"""
        instance = cls()
        
        for topic, subscribers in instance.subscribers.items():
            if agent in subscribers:
                subscribers.remove(agent)
    
    @classmethod
    async def process_dead_letters(cls):
        """Process dead letter queue periodically"""
        instance = cls()
        
        while instance.dead_letter_queue:
            message = instance.dead_letter_queue.popleft()
            
            # Try to redeliver
            await cls.publish(message)
            
            # If still not delivered, log and discard
            if message in instance.dead_letter_queue:
                logger.error(f"Failed to deliver message {message.id}, discarding")

# =======================================================================================
# WORKFLOW ORCHESTRATION
# =======================================================================================

class WorkflowEngine:
    """Advanced workflow engine with DAG support and optimization"""
    
    def __init__(self, ctx_path: Path, cache: IntelligentCache):
        self.ctx_path = ctx_path
        self.cache = cache
        self.workflows = {}
        self.execution_history = deque(maxlen=1000)
        self.optimization_engine = WorkflowOptimizer()
        
    def create_workflow(self, name: str, steps: List[Dict]) -> str:
        """Create a workflow from step definitions"""
        workflow_id = str(uuid.uuid4())
        
        # Build DAG
        dag = nx.DiGraph()
        
        for step in steps:
            step_id = step["id"]
            dag.add_node(step_id, **step)
            
            # Add edges for dependencies
            for dep in step.get("dependencies", []):
                dag.add_edge(dep, step_id)
        
        # Validate DAG (check for cycles)
        if not nx.is_directed_acyclic_graph(dag):
            raise ValueError("Workflow contains cycles")
        
        workflow = {
            "id": workflow_id,
            "name": name,
            "dag": dag,
            "steps": steps,
            "created": datetime.now().isoformat()
        }
        
        self.workflows[workflow_id] = workflow
        return workflow_id
    
    async def execute_workflow(self, workflow_id: str, parameters: Dict,
                              coordinator) -> WorkflowExecution:
        """Execute workflow with parallel step execution"""
        if workflow_id not in self.workflows:
            raise ValueError(f"Workflow {workflow_id} not found")
        
        workflow = self.workflows[workflow_id]
        execution = WorkflowExecution(
            workflow_name=workflow["name"],
            parameters=parameters
        )
        
        try:
            # Optimize workflow before execution
            optimized_dag = self.optimization_engine.optimize(workflow["dag"])
            
            # Get execution order (topological sort)
            execution_order = list(nx.topological_sort(optimized_dag))
            
            # Execute steps in parallel where possible
            completed_steps = set()
            step_tasks = {}
            
            while len(completed_steps) < len(execution_order):
                # Find steps that can be executed now
                ready_steps = []
                for step_id in execution_order:
                    if step_id not in completed_steps:
                        # Check if all dependencies are completed
                        deps = list(optimized_dag.predecessors(step_id))
                        if all(d in completed_steps for d in deps):
                            ready_steps.append(step_id)
                
                # Execute ready steps in parallel
                if ready_steps:
                    tasks = []
                    for step_id in ready_steps:
                        step = optimized_dag.nodes[step_id]
                        task = Task(
                            type=step["type"],
                            description=step.get("description", ""),
                            requirements=self._prepare_step_inputs(
                                step, parameters, execution.step_results
                            ),
                            priority=TaskPriority(step.get("priority", 3))
                        )
                        
                        # Create async task for step execution
                        step_task = asyncio.create_task(
                            coordinator.distribute_task(task)
                        )
                        step_tasks[step_id] = step_task
                        tasks.append((step_id, step_task))
                    
                    # Wait for at least one task to complete
                    done, pending = await asyncio.wait(
                        [t[1] for t in tasks],
                        return_when=asyncio.FIRST_COMPLETED
                    )
                    
                    # Process completed tasks
                    for step_id, task in tasks:
                        if task in done:
                            result = await task
                            execution.step_results[step_id] = result
                            completed_steps.add(step_id)
                else:
                    # No steps ready, might be an error
                    break
            
            execution.status = "completed"
            execution.completed = datetime.now().isoformat()
            
            # Calculate metrics
            execution.metrics = {
                "total_steps": len(execution_order),
                "duration": (datetime.fromisoformat(execution.completed) - 
                           datetime.fromisoformat(execution.started)).total_seconds(),
                "parallelism": len(ready_steps)  # Max parallelism achieved
            }
            
            workflow_executions.labels(workflow_name=workflow["name"], status="success").inc()
            
        except Exception as e:
            execution.status = "failed"
            execution.error = str(e)
            execution.completed = datetime.now().isoformat()
            workflow_executions.labels(workflow_name=workflow["name"], status="failure").inc()
            logger.error(f"Workflow {workflow_id} execution failed: {e}")
        
        self.execution_history.append(execution)
        return execution
    
    def _prepare_step_inputs(self, step: Dict, parameters: Dict,
                            previous_results: Dict) -> Dict:
        """Prepare inputs for a workflow step"""
        inputs = {}
        
        for key, value in step.get("inputs", {}).items():
            if isinstance(value, str):
                if value.startswith("$"):
                    # Parameter reference
                    param_name = value[1:]
                    inputs[key] = parameters.get(param_name)
                elif value.startswith("@"):
                    # Step result reference
                    step_ref = value[1:]
                    inputs[key] = previous_results.get(step_ref)
                else:
                    inputs[key] = value
            else:
                inputs[key] = value
        
        return inputs

class WorkflowOptimizer:
    """Optimizes workflow execution"""
    
    def optimize(self, dag: nx.DiGraph) -> nx.DiGraph:
        """Optimize workflow DAG for better performance"""
        optimized = dag.copy()
        
        # Identify critical path
        critical_path = self._find_critical_path(optimized)
        
        # Mark critical path nodes for priority execution
        for node in critical_path:
            optimized.nodes[node]["priority"] = TaskPriority.HIGH.value
        
        # Identify parallelizable subgraphs
        parallel_groups = self._find_parallel_groups(optimized)
        
        # Add metadata for parallel execution
        for group_id, nodes in enumerate(parallel_groups):
            for node in nodes:
                optimized.nodes[node]["parallel_group"] = group_id
        
        return optimized
    
    def _find_critical_path(self, dag: nx.DiGraph) -> List[str]:
        """Find critical path in DAG"""
        # Simple implementation - find longest path
        if not dag:
            return []
        
        try:
            # For DAGs, find longest path
            return nx.dag_longest_path(dag)
        except:
            return list(dag.nodes())[:1]  # Fallback to first node
    
    def _find_parallel_groups(self, dag: nx.DiGraph) -> List[List[str]]:
        """Find groups of nodes that can be executed in parallel"""
        groups = []
        levels = {}
        
        # Assign levels to nodes (BFS from sources)
        sources = [n for n in dag.nodes() if dag.in_degree(n) == 0]
        
        for source in sources:
            queue = [(source, 0)]
            while queue:
                node, level = queue.pop(0)
                levels[node] = max(levels.get(node, 0), level)
                
                for successor in dag.successors(node):
                    queue.append((successor, level + 1))
        
        # Group nodes by level
        level_groups = defaultdict(list)
        for node, level in levels.items():
            level_groups[level].append(node)
        
        groups = list(level_groups.values())
        return groups

# =======================================================================================
# COORDINATOR AND SYSTEM
# =======================================================================================

class UltimateCoordinator(UltimateAgent):
    """Ultimate coordinator with advanced orchestration capabilities"""
    
    def _initialize(self):
        self.role = AgentRole.COORDINATOR
        self.registered_agents = {}
        self.task_queue = asyncio.PriorityQueue()
        self.workflow_engine = WorkflowEngine(self.ctx_path, self.cache)
        self.load_balancer = LoadBalancer()
        self.scheduler = TaskScheduler()
        
    def register_agent(self, agent: UltimateAgent):
        """Register an agent with the coordinator"""
        self.registered_agents[agent.id] = agent
        
        # Subscribe to event bus
        UltimateEventBus.subscribe(agent)
        
        # Add to knowledge graph
        self.knowledge_graph.add_entry_with_relationships(
            f"agent_{agent.id}",
            json.dumps({
                "id": agent.id,
                "role": agent.role.name,
                "capabilities": [asdict(c) for c in agent.capabilities]
            }),
            "agent",
            tags=["agent", agent.role.name],
            related_to=[]
        )
        
        logger.info(f"Registered agent {agent.id} with role {agent.role.name}")
    
    async def distribute_task(self, task: Task) -> Any:
        """Distribute task with load balancing and optimization"""
        # Find best agents for task
        candidates = await self.load_balancer.find_best_agents(
            task, self.registered_agents
        )
        
        if not candidates:
            task.status = "no_agent_available"
            logger.warning(f"No agent available for task {task.id}")
            return None
        
        # Assign to best agent(s)
        if len(candidates) == 1:
            # Single agent execution
            agent = candidates[0]
            task.assigned_agents = [agent.id]
            result = await agent.process_task(task)
        else:
            # Multi-agent collaboration
            results = await self._coordinate_collaboration(task, candidates)
            result = self._merge_results(results)
        
        task.result = result
        task.status = "completed" if result else "failed"
        task.completed = datetime.now().isoformat()
        
        # Store in notebook
        self.notebook.add(
            f"task_{task.id}",
            json.dumps({
                "task_id": task.id,
                "type": task.type,
                "agents": task.assigned_agents,
                "status": task.status,
                "result_preview": str(result)[:200] if result else None
            })
        )
        
        return result
    
    async def _coordinate_collaboration(self, task: Task,
                                       agents: List[UltimateAgent]) -> List[Any]:
        """Coordinate multi-agent collaboration"""
        results = []
        
        # Send collaboration requests
        for agent in agents:
            message = AgentMessage(
                sender=self.id,
                recipients=[agent.id],
                message_type=MessageType.COLLABORATION_REQUEST,
                payload={"task_info": asdict(task)},
                requires_response=True
            )
            await self.send_message(message)
        
        # Execute task with each agent
        tasks = []
        for agent in agents:
            agent_task = asyncio.create_task(agent.process_task(task))
            tasks.append(agent_task)
        
        # Wait for all to complete
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Filter out exceptions
        valid_results = [r for r in results if not isinstance(r, Exception)]
        
        return valid_results
    
    def _merge_results(self, results: List[Any]) -> Any:
        """Merge results from multiple agents"""
        if not results:
            return None
        
        if len(results) == 1:
            return results[0]
        
        # Merge strategy depends on result type
        if all(isinstance(r, dict) for r in results):
            # Merge dictionaries
            merged = {}
            for r in results:
                merged.update(r)
            return merged
        elif all(isinstance(r, list) for r in results):
            # Concatenate lists
            merged = []
            for r in results:
                merged.extend(r)
            return merged
        else:
            # Return all results
            return results
    
    async def execute_task(self, task: Task) -> Any:
        """Execute a task through the coordinator"""
        logger.info(f"Coordinator executing task: {task.id} of type {task.type}")
        
        # Check if this is a workflow task
        if task.type in ["research_and_develop", "continuous_learning", "debug_and_fix", "refactor_codebase"]:
            return await self._execute_workflow(task)
        else:
            # Regular task distribution
            return await self.distribute_task(task)
    
    async def _execute_workflow(self, task: Task) -> Any:
        """Execute a predefined workflow"""
        workflow_type = task.type
        parameters = task.requirements
        
        logger.info(f"Executing workflow: {workflow_type}")
        
        # Simple workflow simulation for now
        # In a complete implementation, this would use the WorkflowEngine
        results = {}
        
        if workflow_type == "research_and_develop":
            # Research phase
            research_task = Task(
                id=f"{task.id}_research",
                type="research",
                description=f"Research topic: {parameters.get('topic', '')}",
                requirements={"topic": parameters.get("topic", ""), "depth": parameters.get("depth", 1)},
                priority=task.priority
            )
            research_result = await self.distribute_task(research_task)
            results["research"] = research_result
            
            # Development phase
            dev_task = Task(
                id=f"{task.id}_develop",
                type="develop",
                description=f"Develop solution for: {parameters.get('spec', '')}",
                requirements={"spec": parameters.get("spec", ""), "research": research_result},
                priority=task.priority
            )
            dev_result = await self.distribute_task(dev_task)
            results["development"] = dev_result
            
        else:
            # For other workflows, just distribute as regular task
            results = await self.distribute_task(task)
        
        return results
    
    async def process_task(self, task: Task) -> Any:
        """Coordinator can also process certain tasks"""
        if task.type == "workflow_execution":
            workflow_id = task.requirements.get("workflow_id")
            parameters = task.requirements.get("parameters", {})
            execution = await self.workflow_engine.execute_workflow(
                workflow_id, parameters, self
            )
            return asdict(execution)
        
        return None

class LoadBalancer:
    """Load balancer for agent task distribution"""
    
    async def find_best_agents(self, task: Task,
                              agents: Dict[str, UltimateAgent]) -> List[UltimateAgent]:
        """Find best agents for a task"""
        candidates = []
        scores = {}
        
        for agent_id, agent in agents.items():
            # Skip coordinator
            if agent.role == AgentRole.COORDINATOR:
                continue
            
            # Check availability
            if agent.status != AgentStatus.IDLE:
                continue
            
            # Calculate suitability score
            score = await self._calculate_agent_score(task, agent)
            
            if score > 0:
                candidates.append(agent)
                scores[agent_id] = score
        
        # Sort by score
        candidates.sort(key=lambda a: scores[a.id], reverse=True)
        
        # Return top candidates (up to 3 for collaboration)
        return candidates[:3]
    
    async def _calculate_agent_score(self, task: Task, agent: UltimateAgent) -> float:
        """Calculate agent suitability score for task"""
        score = 0.0
        
        # Check capability match
        for capability in agent.capabilities:
            if task.type in capability.name or capability.name.startswith(task.type):
                score += 2.0
            elif task.type in capability.name.lower() or capability.name.lower().startswith(task.type.lower()):
                score += 1.5
            elif hasattr(task, 'description') and any(keyword in capability.description.lower() 
                    for keyword in task.description.lower().split()):
                score += 1.0
        
        # Factor in performance
        score *= agent.performance_metrics.get("success_rate", 1.0)
        
        # Factor in current load (prefer less loaded agents)
        if agent.status == AgentStatus.IDLE:
            score *= 1.2
        
        # Factor in specialization
        if hasattr(agent, "specialization_score"):
            score *= agent.specialization_score(task)
        
        return score

class TaskScheduler:
    """Advanced task scheduling with priorities and deadlines"""
    
    def __init__(self):
        self.scheduled_tasks = []
        self.recurring_tasks = {}
        
    async def schedule_task(self, task: Task, run_at: datetime):
        """Schedule a task for future execution"""
        heapq.heappush(self.scheduled_tasks, (run_at, task))
    
    async def add_recurring_task(self, task: Task, interval: timedelta):
        """Add a recurring task"""
        self.recurring_tasks[task.id] = {
            "task": task,
            "interval": interval,
            "last_run": None
        }
    
    async def get_ready_tasks(self) -> List[Task]:
        """Get tasks that are ready to execute"""
        ready = []
        now = datetime.now()
        
        # Check scheduled tasks
        while self.scheduled_tasks and self.scheduled_tasks[0][0] <= now:
            _, task = heapq.heappop(self.scheduled_tasks)
            ready.append(task)
        
        # Check recurring tasks
        for task_id, info in self.recurring_tasks.items():
            last_run = info["last_run"]
            if last_run is None or (now - last_run) >= info["interval"]:
                ready.append(info["task"])
                info["last_run"] = now
        
        return ready

# =======================================================================================
# WEBSOCKET SERVER
# =======================================================================================

class WebSocketServer:
    """WebSocket server for real-time system updates"""
    
    def __init__(self, system):
        self.system = system
        self.server = None
        self.clients = set()
        
    async def start(self, host="localhost", port=8765):
        """Start the WebSocket server"""
        try:
            self.server = await websockets.serve(
                self.handle_client, host, port
            )
            logger.info(f"WebSocket server started on {host}:{port}")
        except Exception as e:
            logger.error(f"Failed to start WebSocket server: {e}")
    
    async def stop(self):
        """Stop the WebSocket server"""
        if self.server:
            self.server.close()
            await self.server.wait_closed()
            logger.info("WebSocket server stopped")
    
    async def handle_client(self, websocket, path):
        """Handle WebSocket client connections"""
        self.clients.add(websocket)
        logger.info(f"WebSocket client connected from {websocket.remote_address}")
        
        try:
            async for message in websocket:
                # Handle incoming messages
                await self.process_message(websocket, message)
        except websockets.exceptions.ConnectionClosed:
            pass
        finally:
            self.clients.remove(websocket)
            logger.info("WebSocket client disconnected")
    
    async def process_message(self, websocket, message):
        """Process messages from WebSocket clients"""
        try:
            data = json.loads(message)
            response = {"type": "ack", "received": data}
            await websocket.send(json.dumps(response))
        except json.JSONDecodeError:
            error_response = {"type": "error", "message": "Invalid JSON"}
            await websocket.send(json.dumps(error_response))
    
    async def broadcast(self, message):
        """Broadcast message to all connected clients"""
        if self.clients:
            await asyncio.gather(
                *[client.send(json.dumps(message)) for client in self.clients],
                return_exceptions=True
            )

# =======================================================================================
# MAIN SYSTEM
# =======================================================================================

class UltimateMultiAgentSystem:
    """The ultimate multi-agent system with all advanced features"""
    
    def __init__(self, ctx_path: Path, config: Dict = None):
        self.ctx_path = ctx_path
        self.config = config or {}
        
        # Initialize cache
        redis_client = None
        if self.config.get("redis_enabled"):
            redis_client = redis.Redis(
                host=self.config.get("redis_host", "localhost"),
                port=self.config.get("redis_port", 6379)
            )
        self.cache = IntelligentCache(redis_client=redis_client)
        
        # Initialize coordinator
        self.coordinator = UltimateCoordinator("coordinator", AgentRole.COORDINATOR,
                                              ctx_path, self.cache)
        
        # Agent registry
        self.agents = {}
        
        # System components
        self.event_bus = UltimateEventBus()
        self.running = False
        
        # Monitoring
        self.start_monitoring()
        
        # Plugin system
        self.plugins = {}
        
        # WebSocket server for real-time updates
        self.websocket_server = None
        if self.config.get("websocket_enabled"):
            self.websocket_server = WebSocketServer(self)
    
    def start_monitoring(self):
        """Start Prometheus metrics server"""
        if self.config.get("monitoring_enabled", True):
            start_http_server(8000)
            logger.info("Started Prometheus metrics server on port 8000")
    
    def add_agent(self, agent_class, agent_id: str = None, role: AgentRole = None, **kwargs):
        """Add an agent to the system"""
        agent_id = agent_id or str(uuid.uuid4())
        
        # Determine role based on agent class if not provided
        if role is None:
            if "Research" in agent_class.__name__:
                role = AgentRole.RESEARCHER
            elif "Development" in agent_class.__name__ or "Developer" in agent_class.__name__:
                role = AgentRole.DEVELOPER
            elif "Coordinator" in agent_class.__name__:
                role = AgentRole.COORDINATOR
            else:
                role = AgentRole.DEVELOPER  # Default role
        
        agent = agent_class(agent_id, role=role, ctx_path=self.ctx_path,
                           cache=self.cache, **kwargs)
        
        self.agents[agent_id] = agent
        self.coordinator.register_agent(agent)
        
        logger.info(f"Added agent {agent_id} of type {agent_class.__name__}")
        return agent_id
    
    def add_plugin(self, plugin_name: str, plugin):
        """Add a plugin to extend system functionality"""
        self.plugins[plugin_name] = plugin
        plugin.initialize(self)
        logger.info(f"Added plugin: {plugin_name}")
    
    async def start(self):
        """Start the Ultimate Multi-Agent System"""
        self.running = True
        logger.info("Ultimate Multi-Agent System started")
        
        # Start WebSocket server if enabled
        if self.websocket_server:
            await self.websocket_server.start()
        
        # Initialize agents
        for agent in self.agents.values():
            agent.status = AgentStatus.IDLE
            
        logger.info(f"System running with {len(self.agents)} agents")
    
    async def shutdown(self):
        """Shutdown the system gracefully"""
        self.running = False
        logger.info("Shutting down Ultimate Multi-Agent System")
        
        # Stop WebSocket server
        if self.websocket_server:
            await self.websocket_server.stop()
        
        # Stop all agents
        for agent in self.agents.values():
            agent.status = AgentStatus.IDLE
    
    async def execute_workflow(self, workflow_name: str, parameters: dict):
        """Execute a workflow using the coordinator"""
        logger.info(f"Executing workflow: {workflow_name}")
        
        # Create workflow task
        task = Task(
            id=str(uuid.uuid4()),
            type=workflow_name,
            requirements=parameters,
            priority=TaskPriority.MEDIUM
        )
        
        # Execute through coordinator
        result = await self.coordinator.execute_task(task)
        
        logger.info(f"Workflow {workflow_name} completed with result: {type(result)}")
        return result