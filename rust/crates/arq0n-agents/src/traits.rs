//! OjAgent trait — interface for all agent implementations.

use arq0n_core::{AgentContext, AgentResult, ARQ0NError};

/// Core agent trait for all ARQ0N agents.
///
/// Renamed from `Agent` to `OjAgent` to avoid collision with `rig::agent::Agent`.
/// Async to support rig-core's async model.
#[async_trait::async_trait]
pub trait OjAgent: Send + Sync {
    fn agent_id(&self) -> &str;
    fn accepts_tools(&self) -> bool {
        false
    }
    async fn run(
        &self,
        input: &str,
        context: Option<&AgentContext>,
    ) -> Result<AgentResult, ARQ0NError>;
}
