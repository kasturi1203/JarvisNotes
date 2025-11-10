import os
from dotenv import load_dotenv
from typing import List
import chromadb
from pathlib import Path
from groq import Groq

class NotesAssistantGroq:
    """Personal AI Assistant using Groq (Super Fast & Free!)."""
    
    def __init__(self, notes_directory: str = "./my_notes", db_path: str = "./chroma_db", 
                 groq_api_key: str = None, model: str = "llama-3.3-70b-versatile"):
        """
        Initialize the Notes Assistant with Groq.
        
        Args:
            notes_directory: Path to folder containing your notes
            db_path: Path where ChromaDB will store the vector database
            groq_api_key: Groq API key (get free at console.groq.com)
            model: Groq model to use (llama-3.3-70b-versatile, llama-3.1-8b-instant, etc.)
        """
        self.notes_dir = Path(notes_directory)
        self.db_path = db_path
        self.model = model
        
        # Initialize Groq client
        api_key = groq_api_key or os.environ.get("GROQ_API_KEY")
        if not api_key:
            print("\n⚠ WARNING: No Groq API key found!")
            print("  Get a free key at: https://console.groq.com/keys")
            print("  Then set it: set GROQ_API_KEY=your-key-here")
            self.client = None
        else:
            self.client = Groq(api_key=api_key)
        
        # Initialize ChromaDB
        self.chroma_client = chromadb.PersistentClient(path=db_path)
        self.collection = self.chroma_client.get_or_create_collection(
            name="my_notes",
            metadata={"description": "Personal notes collection"}
        )
        
        print(f"✓ Notes Assistant initialized (Groq)")
        print(f"✓ Vector DB location: {db_path}")
        print(f"✓ Notes directory: {notes_directory}")
        print(f"✓ Model: {model}")
        print(f"✓ Speed: ⚡ SUPER FAST (Groq LPU)")
    
    def ingest_notes(self, file_extensions: List[str] = ['.txt', '.md']):
        """Read all notes and add them to vector database."""
        if not self.notes_dir.exists():
            self.notes_dir.mkdir(parents=True)
            print(f"✓ Created notes directory: {self.notes_dir}")
            return
        
        notes_files = []
        for ext in file_extensions:
            notes_files.extend(self.notes_dir.glob(f"**/*{ext}"))
        
        if not notes_files:
            print(f"⚠ No notes found in {self.notes_dir}")
            return
        
        documents = []
        metadatas = []
        ids = []
        
        for file_path in notes_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                chunks = self._chunk_text(content, chunk_size=1000)
                
                for j, chunk in enumerate(chunks):
                    documents.append(chunk)
                    metadatas.append({
                        "filename": file_path.name,
                        "filepath": str(file_path),
                        "chunk": j
                    })
                    ids.append(f"{file_path.stem}_{j}")
                
                print(f"✓ Processed: {file_path.name} ({len(chunks)} chunks)")
            except Exception as e:
                print(f"✗ Error processing {file_path.name}: {e}")
        
        if documents:
            self.collection.add(
                documents=documents,
                metadatas=metadatas,
                ids=ids
            )
            print(f"\n✓ Successfully ingested {len(documents)} chunks from {len(notes_files)} files")
    
    def _chunk_text(self, text: str, chunk_size: int = 1000, overlap: int = 200) -> List[str]:
        """Split text into overlapping chunks."""
        chunks = []
        start = 0
        text_length = len(text)
        
        while start < text_length:
            end = start + chunk_size
            chunk = text[start:end]
            chunks.append(chunk)
            start += chunk_size - overlap
        
        return chunks if chunks else [text]
    
    def query(self, question: str, n_results: int = 3) -> str:
        """Ask a question and get an answer based on your notes."""
        if not self.client:
            return "Error: No Groq API key set. Get one at https://console.groq.com/keys"
        
        # Retrieve relevant notes
        results = self.collection.query(
            query_texts=[question],
            n_results=n_results
        )
        
        if not results['documents'][0]:
            return "I couldn't find any relevant information in your notes. Try adding more notes or rephrasing your question."
        
        # Prepare context
        context_parts = []
        for doc, metadata in zip(results['documents'][0], results['metadatas'][0]):
            context_parts.append(f"[From {metadata['filename']}]\n{doc}")
        
        context = "\n\n".join(context_parts)
        
        # Create prompt
        prompt = f"""You are a helpful assistant that answers questions based on the user's personal notes.

Here are the relevant excerpts from the notes:

{context}

Question: {question}

Please provide a clear, concise answer based ONLY on the information in the notes above. If the notes don't contain enough information to answer the question, say so."""

        try:
            print("🤔 Thinking...", flush=True)
            
            # Call Groq API
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                model=self.model,
                temperature=0.7,
                max_tokens=1024,
            )
            
            return chat_completion.choices[0].message.content
        
        except Exception as e:
            return f"Error: {str(e)}"
    
    def chat(self):
        """Start an interactive chat session."""
        print("\n" + "="*60)
        print("Personal Notes Assistant - Interactive Mode (Groq)")
        print("="*60)
        print("Ask questions about your notes. Type 'quit' or 'exit' to stop.\n")
        
        while True:
            try:
                question = input("You: ").strip()
                
                if question.lower() in ['quit', 'exit', 'q']:
                    print("Goodbye!")
                    break
                
                if not question:
                    continue
                
                print("\nAssistant: ", end="", flush=True)
                answer = self.query(question)
                print(answer + "\n")
            
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"\nError: {e}\n")
    
    def get_stats(self):
        """Display statistics about the notes database."""
        count = self.collection.count()
        print(f"\n📊 Database Statistics:")
        print(f"  Total chunks stored: {count}")
        
        if count > 0:
            sample = self.collection.get(limit=1)
            if sample['metadatas']:
                print(f"  Example file: {sample['metadatas'][0]['filename']}")


# Example usage
if __name__ == "__main__":
    # Initialize with Groq
    assistant = NotesAssistantGroq(
    notes_directory="./my_notes",
    db_path="./chroma_db",
    groq_api_key=None
)
    
    print("\n📚 Ingesting notes...")
    assistant.ingest_notes()
    
    assistant.get_stats()
    assistant.chat()