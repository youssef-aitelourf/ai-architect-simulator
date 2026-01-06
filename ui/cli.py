"""
CLI Interface for AI Architect Simulator

Interactive command-line interface that guides users through the decision process.
"""
import sys
from typing import List, Optional
from models import (
    UseCase,
    DataType,
    DataVolume,
    UpdateFrequency,
    Budget,
    Latency,
    Privacy,
    QualityPriority
)
from core import DecisionEngine


class Colors:
    """ANSI color codes for terminal output"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


class CLI:
    """Interactive CLI for the simulator"""
    
    def __init__(self):
        self.engine = DecisionEngine()
    
    def run(self):
        """Main entry point"""
        self._print_welcome()
        use_case = self._gather_inputs()
        self._show_analysis(use_case)
    
    def _print_welcome(self):
        """Print welcome message"""
        print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*70}")
        print("🏗️  AI ARCHITECT SIMULATOR")
        print("="*70 + Colors.ENDC)
        print(f"{Colors.BLUE}Find the best LLM architecture for your use case{Colors.ENDC}\n")
        print("I'll ask you a few questions to understand your requirements,")
        print("then recommend the optimal strategy: Fine-Tuning, RAG, Vector DB, or Hybrid.\n")
    
    def _gather_inputs(self) -> UseCase:
        """Gather user inputs through interactive questions"""
        print(f"{Colors.BOLD}Let's get started!{Colors.ENDC}\n")
        
        # Data types
        data_types = self._ask_multi_choice(
            "What type(s) of data will you work with?",
            [dt.value for dt in DataType],
            "You can select multiple (comma-separated, e.g., '1,3,5')"
        )
        selected_data_types = [list(DataType)[i] for i in data_types]
        
        # Data volume
        data_volume_idx = self._ask_single_choice(
            "What's your data volume?",
            [
                "Small (< 1GB)",
                "Medium (1GB - 100GB)",
                "Large (> 100GB)"
            ]
        )
        data_volume = list(DataVolume)[data_volume_idx]
        
        # Update frequency
        update_freq_idx = self._ask_single_choice(
            "How often does your data change?",
            [
                "Static (never or rarely)",
                "Low (monthly)",
                "Medium (weekly)",
                "High (daily or more)"
            ]
        )
        update_frequency = list(UpdateFrequency)[update_freq_idx]
        
        # Budget
        budget_idx = self._ask_single_choice(
            "What's your monthly budget?",
            [
                "Low (< $500/month)",
                "Medium ($500 - $5k/month)",
                "High (> $5k/month)"
            ]
        )
        budget = list(Budget)[budget_idx]
        
        # Latency
        latency_idx = self._ask_single_choice(
            "What latency do you require?",
            [
                "Real-time (< 100ms)",
                "Fast (< 1s)",
                "Moderate (1-5s)",
                "Relaxed (> 5s)"
            ]
        )
        latency = list(Latency)[latency_idx]
        
        # Privacy
        privacy_idx = self._ask_single_choice(
            "What are your privacy requirements?",
            [
                "Public (can use cloud APIs)",
                "Sensitive (prefer private but can use cloud)",
                "Confidential (must be on-premise)"
            ]
        )
        privacy = list(Privacy)[privacy_idx]
        
        # Quality priority
        quality_idx = self._ask_single_choice(
            "What's your priority?",
            [
                "Precision (accuracy over speed)",
                "Speed (speed over accuracy)",
                "Balanced (balance both)"
            ]
        )
        quality_priority = list(QualityPriority)[quality_idx]
        
        # Domain specific
        domain_specific = self._ask_yes_no(
            "Does your use case require highly specialized domain knowledge?"
        )
        
        # Optional description
        print(f"\n{Colors.CYAN}[Optional] Briefly describe your use case:{Colors.ENDC}")
        description = input("  > ").strip()
        if not description:
            description = None
        
        return UseCase(
            data_types=selected_data_types,
            data_volume=data_volume,
            update_frequency=update_frequency,
            budget=budget,
            latency=latency,
            privacy=privacy,
            quality_priority=quality_priority,
            domain_specific=domain_specific,
            description=description
        )
    
    def _show_analysis(self, use_case: UseCase):
        """Show analysis and recommendation"""
        print(f"\n{Colors.YELLOW}🔍 Analyzing your requirements...{Colors.ENDC}\n")
        
        # Show use case summary
        print(f"{Colors.BOLD}Your Use Case:{Colors.ENDC}")
        print(use_case)
        
        # Get recommendation
        recommendation = self.engine.evaluate(use_case)
        
        # Display recommendation
        print(f"{Colors.GREEN}{Colors.BOLD}")
        print(recommendation)
        print(Colors.ENDC)
        
        # Ask if they want to see all details
        if self._ask_yes_no("Would you like to see detailed scores for all strategies?"):
            self._show_all_scores(recommendation)
    
    def _show_all_scores(self, recommendation):
        """Show detailed breakdown of all strategies"""
        print(f"\n{Colors.BOLD}{Colors.CYAN}Detailed Strategy Analysis:{Colors.ENDC}\n")
        for score in recommendation.all_scores:
            print(f"{Colors.BOLD}{score.strategy.display_name()}{Colors.ENDC}")
            print(score)
            print()
    
    def _ask_single_choice(self, question: str, options: List[str]) -> int:
        """Ask a single-choice question"""
        print(f"\n{Colors.CYAN}{Colors.BOLD}{question}{Colors.ENDC}")
        for i, option in enumerate(options, 1):
            print(f"  {i}. {option}")
        
        while True:
            try:
                choice = input(f"{Colors.GREEN}  > {Colors.ENDC}").strip()
                idx = int(choice) - 1
                if 0 <= idx < len(options):
                    return idx
                else:
                    print(f"{Colors.RED}  Please enter a number between 1 and {len(options)}{Colors.ENDC}")
            except ValueError:
                print(f"{Colors.RED}  Please enter a valid number{Colors.ENDC}")
            except KeyboardInterrupt:
                print(f"\n{Colors.YELLOW}Goodbye!{Colors.ENDC}")
                sys.exit(0)
    
    def _ask_multi_choice(self, question: str, options: List[str], hint: str = "") -> List[int]:
        """Ask a multi-choice question"""
        print(f"\n{Colors.CYAN}{Colors.BOLD}{question}{Colors.ENDC}")
        if hint:
            print(f"{Colors.YELLOW}  {hint}{Colors.ENDC}")
        for i, option in enumerate(options, 1):
            print(f"  {i}. {option}")
        
        while True:
            try:
                choice = input(f"{Colors.GREEN}  > {Colors.ENDC}").strip()
                indices = [int(x.strip()) - 1 for x in choice.split(',')]
                if all(0 <= idx < len(options) for idx in indices):
                    return indices
                else:
                    print(f"{Colors.RED}  Please enter valid numbers between 1 and {len(options)}{Colors.ENDC}")
            except ValueError:
                print(f"{Colors.RED}  Please enter valid numbers separated by commas{Colors.ENDC}")
            except KeyboardInterrupt:
                print(f"\n{Colors.YELLOW}Goodbye!{Colors.ENDC}")
                sys.exit(0)
    
    def _ask_yes_no(self, question: str) -> bool:
        """Ask a yes/no question"""
        print(f"\n{Colors.CYAN}{question} (y/n){Colors.ENDC}")
        while True:
            try:
                answer = input(f"{Colors.GREEN}  > {Colors.ENDC}").strip().lower()
                if answer in ['y', 'yes']:
                    return True
                elif answer in ['n', 'no']:
                    return False
                else:
                    print(f"{Colors.RED}  Please enter 'y' or 'n'{Colors.ENDC}")
            except KeyboardInterrupt:
                print(f"\n{Colors.YELLOW}Goodbye!{Colors.ENDC}")
                sys.exit(0)


def main():
    """Main entry point"""
    cli = CLI()
    try:
        cli.run()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Goodbye!{Colors.ENDC}")
        sys.exit(0)


if __name__ == "__main__":
    main()
