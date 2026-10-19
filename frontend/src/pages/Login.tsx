/** Sends the reader to the GitHub sign-in route. */

export function Login() {
  return (
    <div className="p-6">
      <h2 className="font-display text-xl font-semibold text-text-primary">Sign in</h2>
      <p className="mt-2 text-text-secondary">
        Sign in with GitHub to see the projects your account can read.
      </p>
      <a href="/api/v1/auth/login" className="mt-4 inline-block text-accent">
        Sign in with GitHub
      </a>
    </div>
  );
}
