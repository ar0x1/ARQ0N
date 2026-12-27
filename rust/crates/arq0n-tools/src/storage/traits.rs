//! MemoryBackend trait for all storage backends.

use arq0n_core::{ARQ0NError, RetrievalResult};
use serde_json::Value;

pub trait MemoryBackend: Send + Sync {
    fn backend_id(&self) -> &str;
    fn store(
        &self,
        content: &str,
        source: &str,
        metadata: Option<&Value>,
    ) -> Result<String, ARQ0NError>;
    fn retrieve(
        &self,
        query: &str,
        top_k: usize,
    ) -> Result<Vec<RetrievalResult>, ARQ0NError>;
    fn delete(&self, doc_id: &str) -> Result<bool, ARQ0NError>;
    fn clear(&self) -> Result<(), ARQ0NError>;
    fn count(&self) -> Result<usize, ARQ0NError>;
}
